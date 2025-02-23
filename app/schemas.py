from pydantic import BaseModel
from typing import List, Optional
from datetime import date, time

class UserBase(BaseModel):
    name: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    class ConfigDict:
        from_attributes = True
class NotificationBase(BaseModel):
    offset: int  # specified in minutes

class NotificationCreate(NotificationBase):
    pass

class NotificationResponse(NotificationBase):
    id: int
    class ConfigDict:
        from_attributes = True

class EventBase(BaseModel):
    name: str
    date: date
    time: time

class EventCreate(EventBase):
    user_ids: List[int] 
    notification_ids: List[int]

class EventResponse(EventBase):
    id: int
    users: List[UserResponse] 
    notifications: List[NotificationResponse] 
    class ConfigDict:
        from_attributes = True
class Token(BaseModel):
    access_token: str
    token_type: str
