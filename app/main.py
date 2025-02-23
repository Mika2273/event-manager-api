from fastapi import FastAPI
from routers import auth_router, user_router, notification_router, event_router
from database import engine, Base
from dotenv import load_dotenv
from contextlib import asynccontextmanager

load_dotenv()

# Create the database tables
def init_db():
    with engine.begin() as conn:
        Base.metadata.create_all

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI()

# Include the routers
app.include_router(auth_router.router)
app.include_router(user_router.router)
app.include_router(notification_router.router)
app.include_router(event_router.router)

@app.get("/")
def home():
    return {"message": "Welcome to Event Manager API"}