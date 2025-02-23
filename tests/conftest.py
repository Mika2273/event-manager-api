import pytest
from fastapi.testclient import TestClient
from main import app
from database import get_db, Base
from dependencies import get_current_user
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

# Test SQLite database
TEST_DATABASE_URL = "sqlite:///:memory:"

# SQLAlchemy engine and session
engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False},poolclass=StaticPool)
TestingSessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

# Override database dependency
@pytest.fixture
def test_db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    yield db
    db.close()
    Base.metadata.drop_all(bind=engine) 


def override_get_current_user():
    return {"user_id": 1, "username": "testuser"}

@pytest.fixture
def client(test_db):
    def override_get_db():
        yield test_db

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_current_user] = override_get_current_user
    return TestClient(app)
