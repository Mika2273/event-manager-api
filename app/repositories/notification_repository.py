from models import Notification
from schemas import NotificationCreate
from sqlalchemy import select
from sqlalchemy.orm import Session
import models
from passlib.context import CryptContext
from fastapi import HTTPException

class NotificationRepository:
    
    @staticmethod
    async def create_notification(db: Session, notification_data: NotificationCreate):
        new_notification = models.Notification(offset=notification_data.offset)
        db.add(new_notification)
        try:
            await db.commit()
            await db.refresh(new_notification)
            return new_notification
        except Exception as e:
            await db.rollback()
            raise HTTPException(status_code=500, detail=str(e))


    @staticmethod
    async def get_notification(db: Session, notification_id: int):
        result = await db.execute(select(models.Notification).where(models.Notification.id == notification_id))
        return result.scalars().first()
    
    @staticmethod
    async def get_notifications(db: Session):
        result = await db.execute(select(models.Notification))
        users = result.scalars().all()
        return users
    
    @staticmethod
    async def delete_notification(db: Session, notification_id: int):        
        result = await db.execute(select(models.Notification).where(models.Notification.id == notification_id))
        notification = result.scalars().first()
        
        if not notification:
            return False
        
        await db.delete(notification)
        await db.commit()
        return True
