from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import Session
import models, database
from schemas import UserCreate, UserResponse
from passlib.context import CryptContext
from repositories.user_repository import UserRepository

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

router = APIRouter(prefix="/users", tags=["users"], include_in_schema=True)

@router.post("/", response_model=UserResponse)
async def create_user(user_data: UserCreate, db: Session = Depends(database.get_db)):
    if not user_data:
        raise HTTPException(status_code=400, detail="Request body is required")
    return await UserRepository.create_user(db, user_data)


@router.get("/", response_model=List[UserResponse])
async def get_users(db: AsyncSession = Depends(database.get_db)):
    return await UserRepository.get_users(db)

@router.get("/{user_id}",response_model=UserResponse)
async def get_user(user_id: int, db: AsyncSession = Depends(database.get_db)):
    user = await UserRepository.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
    
@router.delete("/{user_id}")
async def delete_user(user_id: int, db: AsyncSession = Depends(database.get_db)):
    success = await UserRepository.delete_user(db, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted"}
