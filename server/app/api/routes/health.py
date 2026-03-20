from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/")
async def root():
    return {"message": "Welcome to FastAPI Authentication Demo"}


@router.get("/health")
async def health():
    return {"status": "ok"}
