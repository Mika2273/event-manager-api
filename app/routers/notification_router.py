from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from schemas import NotificationCreate, NotificationResponse
from repositories.notification_repository import NotificationRepository
from dependencies import get_current_user

router = APIRouter(prefix="/notifications", tags=["notifications"], include_in_schema=True)

@router.post("/", response_model=NotificationResponse)
def create_notification(notification_data: NotificationCreate, dict = Depends(get_current_user), db: Session = Depends(get_db)):
    return NotificationRepository.create_notification(db, notification_data)

@router.get("/", response_model=List[NotificationResponse])
def get_notifications(dict = Depends(get_current_user),db: Session = Depends(get_db)):
    return NotificationRepository.get_notifications(db)

@router.get("/{notification_id}",response_model=NotificationResponse)
def get_notification(notification_id: int, dict = Depends(get_current_user), db: Session = Depends(get_db)):
    notification = NotificationRepository.get_notification(db, notification_id)
    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")
    return notification
    
@router.delete("/{notification_id}")
def delete_notification(notification_id: int, dict = Depends(get_current_user), db: Session = Depends(get_db)):
    success = NotificationRepository.delete_notification(db, notification_id)
    if not success:
        raise HTTPException(status_code=404, detail="Notification not found")
    return {"message": "Notification deleted"}
