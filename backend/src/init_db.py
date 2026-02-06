# backend/src/init_db.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .config import DATABASE_URL
from .models.user import User
from .models.todo import Todo
from sqlmodel import SQLModel
import os
from dotenv import load_dotenv

load_dotenv()

# Create engine
engine = create_engine(DATABASE_URL)

def init_db():
    """Initialize the database by creating all tables"""
    # Create all tables
    SQLModel.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

if __name__ == "__main__":
    init_db()