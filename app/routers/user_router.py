from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from passlib.context import CryptContext
from schemas import UserCreate, UserResponse
from repositories.user_repository import UserRepository
from database import get_db
from dependencies import get_current_user

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
router = APIRouter(prefix="/users", tags=["users"], include_in_schema=True)

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user_data: UserCreate, dict = Depends(get_current_user), db: Session = Depends(get_db)):
    return UserRepository.create_user(db, user_data)

@router.get("/", response_model=List[UserResponse])
def get_users(dict = Depends(get_current_user), db: Session = Depends(get_db)):
    return UserRepository.get_users(db)

@router.get("/{user_id}",response_model=UserResponse)
def get_user(user_id: int, dict = Depends(get_current_user), db: Session = Depends(get_db)):
    user = UserRepository.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
    
@router.delete("/{user_id}")
def delete_user(user_id: int, dict = Depends(get_current_user), db: Session = Depends(get_db)):
    success = UserRepository.delete_user(db, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted"}
