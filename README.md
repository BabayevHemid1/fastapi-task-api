# FastAPI Task Manager API (Upgraded)

A more production-ready FastAPI project designed to look better on GitHub and be easier to discuss in interviews.

## Features

- JWT authentication
- Password hashing with bcrypt
- SQLite database with SQLAlchemy
- User registration and login
- Task CRUD operations
- Task ownership control
- Modular project structure
- Environment variable support
- Interactive API docs with Swagger

## Project Structure

```text
fastapi-task-api-upgraded/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── dependencies.py
│   └── routers/
│       ├── auth.py
│       └── tasks.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

### 1) Create and activate virtual environment

**Windows PowerShell**
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

**Windows CMD**
```cmd
py -m venv venv
venv\Scripts\activate
```

### 2) Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 3) Create `.env`

Copy `.env.example` to `.env` and keep the default values for local development.

### 4) Run the API

```bash
py -m uvicorn app.main:app --reload
```

## API Docs

Open:

```text
http://127.0.0.1:8000/docs
```

## Main Endpoints

- `POST /auth/register`
- `POST /auth/login`
- `GET /tasks`
- `POST /tasks`
- `GET /tasks/{task_id}`
- `PUT /tasks/{task_id}`
- `DELETE /tasks/{task_id}`

## Example Login Flow

### Register
```json
{
  "username": "hemid",
  "email": "hemid@example.com",
  "password": "StrongPass123"
}
```

### Login
```json
{
  "username": "hemid",
  "password": "StrongPass123"
}
```

Login returns a JWT access token. Use that token in the **Authorize** button in Swagger as:

```text
Bearer <your_token_here>
```

## Interview Value

This project demonstrates:
- REST API design
- Authentication and authorization
- Database integration
- Secure password handling
- Clean modular architecture
- Environment-based configuration

## Good Next Upgrades

- PostgreSQL
- Alembic migrations
- Docker
- Unit tests with pytest
- Refresh tokens
- Role-based access control
