from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from schemas import EventCreate, EventResponse
from repositories.event_repository import EventRepository
from typing import List
import models, database

router = APIRouter(prefix="/events", tags=["events"], include_in_schema=True)

@router.post("/", response_model=EventResponse)
async def create_event(event_data: EventCreate, db: AsyncSession = Depends(database.get_db)):
    return await EventRepository.create_event(db, event_data)

@router.get("/", response_model=List[EventResponse])
async def get_events(db: AsyncSession = Depends(database.get_db)):
    return await EventRepository.get_events(db)

@router.get("/{event_id}", response_model=EventResponse)
async def get_event(event_id: int, db: AsyncSession = Depends(database.get_db)):
    return await EventRepository.get_event(db, event_id)

@router.delete("/{event_id}")
async def delete_event(event_id: int, db: AsyncSession = Depends(database.get_db)):
    return await EventRepository.delete_event(db, event_id)
