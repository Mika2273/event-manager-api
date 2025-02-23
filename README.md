# Event Manager API

## Overview
**Event Manager API** is a backend service built with **FastAPI** for managing events, users, and notifications.
- **Database**: Uses **PostgreSQL** for data storage, with **SQLAlchemy** as the ORM tool.
  - **SQLAlchemy**: Provides a seamless interaction between the application and the database.
  - Supports both SQL and object-oriented queries for better flexibility.
- **Authentication**: Implements **JWT (JSON Web Token)** for secure authentication and authorization.
  - Ensures stateless authentication across multiple API requests.
  - Tokens are generated on successful login and used for validating user requests.
- **Notifications**: Utilizes **Firebase Cloud Messaging (FCM)** for real-time notifications.
  - Notifies users about important updates such as event status changes.
  - Supports targeted notifications to specific user groups.
- **Features**:
  - **User Management**: Registration, login, and profile updates.
  - **Event Management**: Event creation, modification, and deletion.
  - **Real-time Notifications**: Alerts users based on event status or triggers.

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://gitlab.com/Mika73/event-manager-api.git
cd event-manager-api
```

### 2. Build and Start Containers
Ensure you have Docker and Docker Compose installed.
```bash
docker-compose up -d --build
```

### 3. Database Setup

#### Initialize Database
```bash
docker exec -it postgres_db psql -U user -d postgres -c "CREATE DATABASE event_manager;"
```

#### Configure and Run Migrations
1. Access the FastAPI container:
```bash
docker exec -it fastapi_app bash
```

2. Initialize Alembic (if not already initialized):
```bash
alembic init alembic
```

3. Configure database connection:
- Update `alembic.ini` with your database credentials.
- Ensure `alembic/env.py` is set to use SQLAlchemy models.

4. Create and apply migrations:
```bash
alembic revision --autogenerate -m "create tables"
alembic upgrade head
```

### 4. Environment Variables
Create a `.env` file in the root directory with the following variables:
```ini
DATABASE_URL=postgresql://user:password@postgres_db/event_manager
SECRET_KEY=your_secret_key
FCM_SERVER_KEY=your_fcm_server_key
```

## Usage

### 1. Running the Application
To start the FastAPI application:
```bash
docker-compose up
```
The API will be available at `http://localhost:8000`.

### 2. API Documentation
FastAPI provides automatic interactive API documentation:
- Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
- Redoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

### 3. Available Endpoints
#### User Endpoints
- `POST /users/` - Create a new user
- `GET /users/` - Retrieve all users
- `GET /users/{user_id}` - Retrieve a user
- `DELETE /users/{user_id}` - Delete a user

#### Event Endpoints
- `POST /events/` - Create an event
- `GET /events/{event_id}` - Get event details
- `GET /events/` - List all events
- `DELETE /events/{event_id}` - Delete a event

#### Notification Endpoints
- `POST /notifications/` - Schedule a notification
- `GET /notifications/{notification_id}` - Get notification details
- `GET /notifications/` - List all notifications
- `DELETE /notifications/{notification_id}` - Delete notification event

## Project Structure
```
.
├── app/
│   ├── alembic/                   # Database migrations
│   │   ├── versions/              # Alembic migration versions
│   │   ├── env.py                 # Alembic environment setup
│   │   ├── script.py.mako         # Alembic script template
│   │   ├── README                 # Alembic-related information
│   ├── repositories/              # Database access layer
│   │   ├── event_repository.py    # Event database operations
│   │   ├── notification_repository.py # Notification database operations
│   │   ├── user_repository.py     # User database operations
│   ├── routers/                   # API route definitions
│   │   ├── auth_router.py         # Authentication-related API routes
│   │   ├── event_router.py        # Event-related API routes
│   │   ├── notification_router.py # Notification-related API routes
│   │   ├── user_router.py         # User-related API routes
│   ├── services/                  # Business logic and service layer 
│   │   ├── auth_service.py        # Authentication logic
│   ├── config.py                  # Application configuration and environment variables 
│   ├── database.py                # Database connection setup
│   ├── dependencies.py            # Dependency injection setup and reusable components
│   ├── main.py                    # FastAPI application entry point
│   ├── models.py                  # SQLAlchemy database models
│   ├── schemas.py                 # Pydantic schemas for API requests/responses
│   ├── .env                       # Environment variables
├── .gitignore                     # Git ignore file
├── docker-compose.yml             # Docker setup
├── Dockerfile                     # Docker container setup
├── README.md                      # Project documentation
├── requirements.txt               # Python dependencies
```

## Debug
### View Logs
```
docker logs -f fastapi_app
docker logs -f postgres_db
```

### Access Containers
```
docker exec -it fastapi_app bash
docker exec -it postgres_db bash
```

### Database Access
```
psql -h db -U user -d event_manager
```

## Testing

The project includes comprehensive unit tests for all major components. Tests are written using `pytest` and leverage FastAPI's `TestClient`. Pytest and all test dependencies are pre-installed in the Docker container.

### Running Tests
1. Access the FastAPI container:
```bash
docker exec -it fastapi_app bash
```

2. Run all tests with coverage:
```bash
pytest ./tests 
```

### Test Structure
```
tests/
├── conftest.py            # Test fixtures and configuration
├── test_event.py          # Event-related tests
├── test_notification.py   # Notification-related tests
└── test_user.py           # User-related tests
```

## Contributors
- [Mika Ito](https://gitlab.com/Mika73)

