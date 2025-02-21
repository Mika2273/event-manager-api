from sqlalchemy import Column, Integer, String, Date, Time, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    password = Column(String, nullable=False)
    events = relationship("Event", secondary="event_users", back_populates="users")

class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    date = Column(Date, nullable=False)
    time = Column(Time, nullable=False)

    users = relationship("User", secondary="event_users", back_populates="events")
    notifications = relationship("Notification", secondary="event_notifications", back_populates="events", cascade="all, delete")

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    offset = Column(Integer, unique=True, nullable=False)

    events = relationship("Event", secondary="event_notifications", back_populates="notifications")


class EventUser(Base):
    __tablename__ = "event_users"

    event_id = Column(Integer, ForeignKey("events.id"), primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), primary_key=True)


class EventNotification(Base):
    __tablename__ = "event_notifications"

    event_id = Column(Integer, ForeignKey("events.id"), primary_key=True)
    notification_id = Column(Integer, ForeignKey("notifications.id"), primary_key=True)