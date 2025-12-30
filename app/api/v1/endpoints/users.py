from fastapi import APIRouter, FastAPI, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.dependecies.db import get_db
from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.crud import user as user_crud

router  = APIRouter(prefix="/users", tags=["Users"])

@router.get("/", response_model=list[UserResponse])
async def list_users(db: AsyncSession = Depends(get_db)):
    return await user_crud.get_users(db)

@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(user: UserCreate, db: AsyncSession = Depends(get_db)):
    return await user_crud.create_user(db, user)

