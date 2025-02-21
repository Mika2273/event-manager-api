# Event Manager API

## Overview
Event Manager API is a FastAPI-based backend service for managing events, users, and notifications. It uses PostgreSQL as the database and SQLAlchemy for ORM. Notifications are sent via Firebase Cloud Messaging (FCM).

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

#### Notification Endpoints
- `POST /notifications/` - Schedule a notification
- `GET /notifications/{notification_id}` - Get notification details

## Project Structure
```
.
├── app/
│   ├── alembic/                 # Database migrations
│   │   ├── versions/            # Alembic migration versions
│   │   ├── env.py                # Alembic environment setup
│   │   ├── script.py.mako        # Alembic script template
│   │   ├── README                # Alembic-related information
│   ├── repositories/             # Database access layer
│   │   ├── event_repository.py   # Event database operations
│   │   ├── notification_repository.py # Notification database operations
│   │   ├── user_repository.py    # User database operations
│   ├── routers/                  # API route definitions
│   │   ├── event_router.py       # Event-related API routes
│   │   ├── notification_router.py # Notification-related API routes
│   │   ├── user_router.py        # User-related API routes
│   ├── auth.py                    # Authentication logic
│   ├── database.py                # Database connection setup
│   ├── main.py                    # FastAPI application entry point
│   ├── models.py                   # SQLAlchemy database models
│   ├── schemas.py                  # Pydantic schemas for API requests/responses
│
├── .env                           # Environment variables
├── .gitignore                     # Git ignore file
├── alembic.ini                     # Alembic configuration file
├── docker-compose.yml              # Docker setup
├── Dockerfile                      # Docker container setup
├── README.md                       # Project documentation
├── requirements.txt                 # Python dependencies
```

## Debug
```
docker logs -f fastapi_app
docker logs -f postgres_db
docker exec -it fastapi_app bash
docker exec -it postgres_db bash
psql -h db -U user -d event_manager
```

## Deploy
[fly.io](https://fly.io/docs/postgres/managing/attach-detach/)
```
flyctl deploy
flyctl logs
flyctl postgres create
flyctl postgres connect
flyctl secrets list

fly status -a event-manager-dark-dust-4432
fly logs -a event-manager-dark-dust-4432
fly ssh console -a event-manager-dark-dust-4432
fly postgres attach quiet-hill-6347 --app event-manager-dark-dust-4432
flyctl secrets set DATABASE_URL=
flyctl postgres connect -a quiet-hill-6347

postgres=# \l
postgres=# \c postgres
postgres=# \d users
```

## License
This project is licensed under the MIT License.

## Contributors
- [Mika Ito](https://gitlab.com/Mika73)

