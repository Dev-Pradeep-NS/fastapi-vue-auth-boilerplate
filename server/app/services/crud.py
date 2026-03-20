from datetime import datetime, timezone

from passlib.context import CryptContext
from sqlalchemy.orm import Session

from app.db.models import DBRevokedToken, DBRole, DBUser
from app.schemas.user import UserCreate

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_user_by_username(db: Session, username: str):
    return db.query(DBUser).filter(DBUser.username == username).first()


def get_user_by_email(db: Session, email: str):
    return db.query(DBUser).filter(DBUser.email == email).first()


def get_role_by_name(db: Session, name: str):
    return db.query(DBRole).filter(DBRole.name == name).first()


def create_role(db: Session, name: str, description: str = ""):
    db_role = DBRole(name=name, description=description)
    db.add(db_role)
    db.commit()
    db.refresh(db_role)
    return db_role


def create_user(db: Session, user: UserCreate):
    hashed_password = pwd_context.hash(user.password)
    db_user = DBUser(
        username=user.username,
        email=user.email,
        full_name=user.full_name,
        hashed_password=hashed_password,
    )
    user_role = get_role_by_name(db, "user")
    if user_role:
        db_user.roles.append(user_role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def authenticate_user(db: Session, username: str, password: str):
    login_value = username.strip()
    if "@" in login_value:
        user = get_user_by_email(db, login_value)
    else:
        user = get_user_by_username(db, login_value)
    if not user:
        return False
    if not pwd_context.verify(password, user.hashed_password):
        return False
    return user


def is_token_revoked(db: Session, jti: str) -> bool:
    return (
        db.query(DBRevokedToken).filter(DBRevokedToken.jti == jti).first() is not None
    )


def revoke_token(db: Session, jti: str, token_type: str, expires_at: datetime):
    existing = db.query(DBRevokedToken).filter(DBRevokedToken.jti == jti).first()
    if existing:
        return existing
    if expires_at.tzinfo is not None:
        expires_at = expires_at.astimezone(timezone.utc).replace(tzinfo=None)
    revoked = DBRevokedToken(jti=jti, token_type=token_type, expires_at=expires_at)
    db.add(revoked)
    db.commit()
    db.refresh(revoked)
    return revoked
