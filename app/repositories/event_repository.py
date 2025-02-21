from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.orm import Session

from models import Event, User, Notification, EventUser, EventNotification
from schemas import EventCreate
class EventRepository:

    @staticmethod
    def create_event(db: Session, event_data: EventCreate):
        
        event = Event(
            name=event_data.name,
            date=event_data.date,
            time=event_data.time
        )
        db.add(event)
        db.flush() 

        # Add users
        if event_data.user_ids:
            users  = db.execute(select(User).where(User.id.in_(event_data.user_ids)))
            users = users.scalars().all()
            if not users:
                raise HTTPException(status_code=400, detail="No valid users found")
            for user in users:
                db.add(EventUser(event_id=event.id, user_id=user.id)) 


        # Add notifications
        if event_data.notification_ids:
            notifications  = db.execute(select(Notification).where(Notification.id.in_(event_data.notification_ids)))
            notifications = notifications.scalars().all()
            if not notifications:
                raise HTTPException(status_code=400, detail="No valid notifications found")
            for notification in notifications:
                db.add(EventNotification(event_id=event.id, notification_id=notification.id)) 

        
        db.commit()
        db.refresh(event)

        result = db.execute(
            select(Event)
            .where(Event.id == event.id)
            .options(
                selectinload(Event.users),
                selectinload(Event.notifications)
            )
        )
        return result.scalar_one()

    @staticmethod
    def get_event(db: Session, event_id: int):
        result = db.execute(
            select(Event)
            .where(Event.id == event_id)
            .options(selectinload(Event.users), selectinload(Event.notifications))
        )
        event = result.scalars().first()
        if event is None:
            raise HTTPException(status_code=404, detail="Event not found")
        return event
    
    @staticmethod
    def get_events(db: Session):
        result = db.execute(
            select(Event)
            .options(selectinload(Event.users), selectinload(Event.notifications))
        )
        events = result.scalars().all()
        return events
    
    @staticmethod
    def delete_event(db: Session, event_id: int):
        event = db.query(Event).filter(Event.id == event_id).first()
        if not event:
            raise HTTPException(status_code=404, detail="Event not found")
        
        db.delete(event)
        db.commit()
        return {"message": "Event deleted"}
