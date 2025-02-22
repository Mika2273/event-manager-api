from fastapi import APIRouter, Depends, HTTPException, status
from datetime import timedelta
import jwt
from passlib.context import CryptContext
from schemas import Token
from database import get_db
from sqlalchemy.orm import Session
from repositories.user_repository import UserRepository
from schemas import UserCreate
from config import ACCESS_TOKEN_EXPIRE_MINUTES
from services.auth_service import AuthService

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
router = APIRouter(prefix="/auth", tags=["auth"], include_in_schema=True)


@router.post("/", response_model=Token)
def login_for_access_token(user_data: UserCreate, db: Session = Depends(get_db)):
    user = UserRepository.get_user_by_username(db, user_data.name)
    if not user or not pwd_context.verify(user_data.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=int(ACCESS_TOKEN_EXPIRE_MINUTES))
    access_token = AuthService.create_access_token(
        data={"sub": user.name}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}
