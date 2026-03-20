from datetime import timedelta

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.core.config import ACCESS_TOKEN_EXPIRE_MINUTES
from app.core.rate_limit import InMemoryRateLimiter
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_and_validate_token,
    get_current_active_user,
    oauth2_scheme,
    revoke_token,
)
from app.db.session import get_db
from app.schemas.auth import RefreshTokenRequest, TokenPair
from app.schemas.user import User, UserCreate
from app.services import crud

router = APIRouter(tags=["auth"])

register_limiter = InMemoryRateLimiter(max_requests=10, window_seconds=60)
login_limiter = InMemoryRateLimiter(max_requests=5, window_seconds=60)
refresh_limiter = InMemoryRateLimiter(max_requests=15, window_seconds=60)


@router.post("/register", response_model=User, dependencies=[Depends(register_limiter)])
async def register_user(user: UserCreate, db: Session = Depends(get_db)):
    if crud.get_user_by_username(db, username=user.username):
        raise HTTPException(status_code=400, detail="Username already registered")
    if crud.get_user_by_email(db, email=user.email):
        raise HTTPException(status_code=400, detail="Email already registered")
    new_user = crud.create_user(db=db, user=user)
    return User(
        username=new_user.username,
        email=new_user.email,
        full_name=new_user.full_name,
        disabled=not new_user.is_active,
        roles=[role.name for role in new_user.roles],
    )


@router.post("/token", response_model=TokenPair, dependencies=[Depends(login_limiter)])
async def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    user = crud.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    refresh_token = create_refresh_token(data={"sub": user.username})
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
    }


@router.post(
    "/refresh", response_model=TokenPair, dependencies=[Depends(refresh_limiter)]
)
async def refresh_access_token(
    payload: RefreshTokenRequest,
    db: Session = Depends(get_db),
):
    username, old_jti, old_exp = decode_and_validate_token(
        payload.refresh_token, db, expected_type="refresh"
    )
    crud.revoke_token(db, jti=old_jti, token_type="refresh", expires_at=old_exp)
    db_user = crud.get_user_by_username(db, username=username)
    if not db_user or not db_user.is_active:
        raise HTTPException(status_code=401, detail="Inactive or invalid user")
    access_token = create_access_token(data={"sub": username})
    refresh_token = create_refresh_token(data={"sub": username})
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
    }


@router.post("/logout")
async def logout(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    revoke_token(token, db, expected_type="access")
    return {"message": "Logged out successfully"}


@router.get("/users/me", response_model=User)
async def read_users_me(current_user: User = Depends(get_current_active_user)):
    return current_user


@router.get("/protected")
async def protected_route(current_user: User = Depends(get_current_active_user)):
    return {"message": f"Hello {current_user.full_name}, this is a protected route!"}
