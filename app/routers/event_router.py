from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from schemas import EventCreate, EventResponse
from repositories.event_repository import EventRepository
from typing import List
from dependencies import get_current_user

router = APIRouter(prefix="/events", tags=["events"], include_in_schema=True)

@router.post("/", response_model=EventResponse)
def create_event(event_data: EventCreate, dict = Depends(get_current_user), db: Session = Depends(get_db)):
    return EventRepository.create_event(db, event_data)

@router.get("/", response_model=List[EventResponse])
def get_events(dict = Depends(get_current_user), db: Session = Depends(get_db)):
    return EventRepository.get_events(db)

@router.get("/{event_id}", response_model=EventResponse)
def get_event(event_id: int, dict = Depends(get_current_user), db: Session = Depends(get_db)):
    return EventRepository.get_event(db, event_id)

@router.delete("/{event_id}")
def delete_event(event_id: int, dict = Depends(get_current_user), db: Session = Depends(get_db)):
    return EventRepository.delete_event(db, event_id)
