from sqlalchemy.orm import Session
from models import User
from schemas import UserCreate
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import Session
import models, database
from passlib.context import CryptContext

class UserRepository:
    
    @staticmethod
    async def create_user(db: Session, user_data: UserCreate):
        pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
        hashed_password = pwd_context.hash(user_data.password)
        new_user = models.User(name=user_data.name, password=hashed_password)
        db.add(new_user)
        try:
            await db.commit()
            await db.refresh(new_user)
            return new_user
        except Exception as e:
            await db.rollback()
            raise HTTPException(status_code=500, detail=str(e))


    @staticmethod
    async def get_user(db: Session, user_id: int):
        result = await db.execute(select(models.User).where(models.User.id == user_id))
        return result.scalars().first()
    
    @staticmethod
    async def get_users(db: Session):
        result = await db.execute(select(models.User))
        users = result.scalars().all()
        return users
    
    @staticmethod
    async def delete_user(db: Session, user_id: int):        
        result = await db.execute(select(models.User).where(models.User.id == user_id))
        user = result.scalars().first()
        
        if not user:
            return False
        
        await db.delete(user)
        await db.commit()
        return True
