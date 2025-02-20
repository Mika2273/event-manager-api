# app/main.py
from fastapi import FastAPI
from routers import user_router, notification_router, event_router
from database import engine, Base
from asyncio import run

app = FastAPI()

# Create the database tables
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.on_event("startup")
async def startup_event():
    await init_db()


# Include the routers
app.include_router(user_router.router)
app.include_router(notification_router.router)
app.include_router(event_router.router)

@app.get("/")
def home():
    return {"message": "Welcome to Event Manager API"}