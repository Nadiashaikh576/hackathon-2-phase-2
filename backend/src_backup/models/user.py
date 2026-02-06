# backend/src/models/user.py
from pydantic import BaseModel
from sqlmodel import SQLModel, Field, Relationship, String
from typing import Optional, List, TYPE_CHECKING
from datetime import datetime
import uuid

if TYPE_CHECKING:
    from .todo import Todo

def generate_uuid():
    return str(uuid.uuid4())

class UserBase(SQLModel):
    email: str = Field(unique=True, index=True)
    name: str = Field(sa_column_kwargs={"type_": String(100)})
    # name: str = Field(max_length=100)

class User(UserBase, table=True):
    id: str = Field(default_factory=generate_uuid, primary_key=True)
    email: str = Field(sa_column_kwargs={"unique": True, "index": True})
    name: str = Field(max_length=100)
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    # Relationship to todos
    todos: List["Todo"] = Relationship(back_populates="user")

class UserCreate(UserBase):
    password: str

class UserRead(UserBase):
    id: str
    created_at: datetime
    updated_at: datetime

class UserUpdate(SQLModel):
    name: Optional[str] = None
    email: Optional[str] = None

class LoginRequest(BaseModel):
    email: str
    password: str


# Alias for compatibility
UserResponse = UserRead