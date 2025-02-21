from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from schemas import NotificationCreate
import models

class NotificationRepository:
    
    @staticmethod
    def create_notification(db: Session, notification_data: NotificationCreate):
        new_notification = models.Notification(offset=notification_data.offset)
        db.add(new_notification)
        try:
            db.commit()
            db.refresh(new_notification)
            return new_notification
        except Exception as e:
            db.rollback()
            raise HTTPException(status_code=500, detail=str(e))


    @staticmethod
    def get_notification(db: Session, notification_id: int):
        result = db.execute(select(models.Notification).where(models.Notification.id == notification_id))
        return result.scalars().first()
    
    @staticmethod
    def get_notifications(db: Session):
        result = db.execute(select(models.Notification))
        users = result.scalars().all()
        return users
    
    @staticmethod
    def delete_notification(db: Session, notification_id: int):        
        result = db.execute(select(models.Notification).where(models.Notification.id == notification_id))
        notification = result.scalars().first()
        
        if not notification:
            return False
        
        db.delete(notification)
        db.commit()
        return True
