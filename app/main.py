# app/main.py
from fastapi import FastAPI
from routers import user_router, notification_router, event_router
from database import engine, Base

app = FastAPI()

# Create the database tables
def init_db():
    with engine.begin() as conn:
        Base.metadata.create_all

@app.on_event("startup")
def startup_event():
    init_db()

# Include the routers
app.include_router(user_router.router)
app.include_router(notification_router.router)
app.include_router(event_router.router)

@app.get("/")
def home():
    return {"message": "Welcome to Event Manager API"}