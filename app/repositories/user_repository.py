from models import User
from schemas import UserCreate
from sqlalchemy import select
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from fastapi import HTTPException

class UserRepository:
    
    @staticmethod
    def create_user(db: Session, user_data: UserCreate):
        pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        hashed_password = pwd_context.hash(user_data.password)
        new_user = User(name=user_data.name, password=hashed_password)
        db.add(new_user)
        try:
            db.commit()
            db.refresh(new_user)
            return new_user
        except Exception as e:
            db.rollback()
            raise HTTPException(status_code=500, detail=str(e))


    @staticmethod
    def get_user(db: Session, user_id: int):
        result = db.execute(select(User).where(User.id == user_id))
        return result.scalars().first()
    
    @staticmethod
    def get_user_by_username(db: Session, user_name: str):
        result = db.execute(select(User).where(User.name == user_name))
        return result.scalars().first()
    
    @staticmethod
    def get_users(db: Session):
        result = db.execute(select(User))
        users = result.scalars().all()
        return users
    
    @staticmethod
    def delete_user(db: Session, user_id: int):        
        result = db.execute(select(User).where(User.id == user_id))
        user = result.scalars().first()
        
        if not user:
            return False
        
        db.delete(user)
        db.commit()
        return True
