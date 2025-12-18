from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.service import AuthService
from app.db.dependencies import get_db
from app.schemas.auth import RegisterSchema, LoginSchema

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", status_code=201)
async def register(
    data: RegisterSchema,
    db: AsyncSession = Depends(get_db),
):
    user = await AuthService.register(
        db,
        data.email,
        data.password,
    )
    return {"email": user.email, "role": user.role}


@router.post("/login")
async def login(
    data: LoginSchema,
    db: AsyncSession = Depends(get_db),
):
    token = await AuthService.login(
        db,
        data.email,
        data.password,
    )
    return {"access_token": token, "token_type": "bearer"}
