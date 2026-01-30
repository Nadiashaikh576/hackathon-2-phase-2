# Quickstart Guide: Todo Backend API & Database

## Overview
This guide provides a quick introduction to setting up and using the Todo API backend with secure user isolation.

## Prerequisites
- Python 3.11+
- FastAPI
- SQLModel
- Neon Serverless PostgreSQL account
- JWT authentication system from Spec 1

## Setting Up the Backend (FastAPI + SQLModel)

1. Install required dependencies:
```bash
pip install fastapi sqlmodel pyjwt python-multipart python-dotenv psycopg2-binary
```

2. Set up environment variables:
```bash
# .env
DATABASE_URL="postgresql://username:password@ep-xxx.us-east-1.aws.neon.tech/dbname?sslmode=require"
BETTER_AUTH_SECRET="your-super-secret-jwt-signing-key-here"
```

3. Create the database models using SQLModel:
```python
# models.py
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(unique=True, index=True)
    name: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship to todos
    todos: list["Todo"] = Relationship(back_populates="user")

class Todo(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    title: str = Field(max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    
    # Relationship to user
    user: User = Relationship(back_populates="todos")
```

4. Create JWT verification middleware:
```python
# middleware/auth.py
from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from typing import Optional
import os

security = HTTPBearer()

SECRET_KEY = os.getenv("BETTER_AUTH_SECRET")
ALGORITHM = "HS256"

def verify_jwt_token(credentials: HTTPAuthorizationCredentials = Security(security)):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

5. Implement the API endpoints:
```python
# api/todos.py
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from typing import List
from models import Todo, User
from middleware.auth import verify_jwt_token
from database import get_session

router = APIRouter(prefix="/users/{user_id}", tags=["todos"])

@router.get("/todos", response_model=List[Todo])
def get_todos(
    user_id: int,
    current_user: dict = Depends(verify_jwt_token),
    session: Session = Depends(get_session)
):
    # Verify that the requested user matches the authenticated user
    if str(current_user.get("sub")) != str(user_id):
        raise HTTPException(status_code=403, detail="Not authorized")
    
    # Get todos for the authenticated user
    statement = select(Todo).where(Todo.user_id == user_id)
    todos = session.exec(statement).all()
    return todos

@router.post("/todos", response_model=Todo)
def create_todo(
    user_id: int,
    todo: Todo,
    current_user: dict = Depends(verify_jwt_token),
    session: Session = Depends(get_session)
):
    # Verify that the requested user matches the authenticated user
    if str(current_user.get("sub")) != str(user_id):
        raise HTTPException(status_code=403, detail="Not authorized")
    
    # Create the new todo
    todo.user_id = user_id
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo
```

## Testing the API

1. Start the development server:
```bash
uvicorn main:app --reload
```

2. Test the endpoints using curl or a tool like Postman:
```bash
# Get all todos for user 1
curl -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     http://localhost:8000/users/1/todos

# Create a new todo for user 1
curl -X POST \
     -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"title": "New Todo", "description": "A sample todo"}' \
     http://localhost:8000/users/1/todos
```

## Security Best Practices

- Always validate JWT tokens on the backend before processing requests
- Never trust user IDs sent from the frontend without JWT verification
- Ensure JWT tokens have appropriate expiration times
- Store the `BETTER_AUTH_SECRET` securely as an environment variable
- Return 401 Unauthorized for invalid or missing tokens
- Validate resource ownership on every request to protected endpoints
- Use HTTPS in production to protect JWT tokens in transit