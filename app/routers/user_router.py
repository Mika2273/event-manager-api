from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from passlib.context import CryptContext
import database
from schemas import UserCreate, UserResponse
from repositories.user_repository import UserRepository

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

router = APIRouter(prefix="/users", tags=["users"], include_in_schema=True)

@router.post("/", response_model=UserResponse)
def create_user(user_data: UserCreate, db: Session = Depends(database.get_db)):
    if not user_data:
        raise HTTPException(status_code=400, detail="Request body is required")
    return UserRepository.create_user(db, user_data)


@router.get("/", response_model=List[UserResponse])
def get_users(db: Session = Depends(database.get_db)):
    return UserRepository.get_users(db)

@router.get("/{user_id}",response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(database.get_db)):
    user = UserRepository.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
    
@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(database.get_db)):
    success = UserRepository.delete_user(db, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted"}
