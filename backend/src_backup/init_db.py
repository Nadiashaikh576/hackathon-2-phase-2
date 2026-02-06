# backend/src/init_db.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from .database import SQLALCHEMY_DATABASE_URL
from .models.user import Base as UserBase
from .models.task import Base as TaskBase
import os
from dotenv import load_dotenv

load_dotenv()

# Create engine
engine = create_engine(SQLALCHEMY_DATABASE_URL)

def init_db():
    """Initialize the database by creating all tables"""
    # Create all tables
    UserBase.metadata.create_all(bind=engine)
    TaskBase.metadata.create_all(bind=engine)
    print("Database tables created successfully!")

if __name__ == "__main__":
    init_db()