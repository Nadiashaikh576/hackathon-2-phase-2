# backend/src/database.py
from sqlmodel import create_engine, Session
from sqlalchemy.pool import QueuePool
from .config import DATABASE_URL


# Create engine with the database URL
# Determine if we're using PostgreSQL or SQLite to set appropriate connect_args
if DATABASE_URL.startswith("postgresql"):
    connect_args = {"sslmode": "require"}  # Required for Neon PostgreSQL connections
else:
    connect_args = {}  # SQLite doesn't need sslmode

engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=10,  # Number of connections to maintain in the pool
    max_overflow=20,  # Number of connections beyond pool_size
    pool_pre_ping=True,  # Verify connections before using them
    pool_recycle=3600,  # Recycle connections after 1 hour
    echo=False,  # Set to True for SQL query logging
    connect_args=connect_args
)


def create_db_and_tables():
    """Create database tables"""
    from .models.user import User
    from .models.todo import Todo
    from sqlmodel import SQLModel
    SQLModel.metadata.create_all(engine)


def get_db():
    """Dependency to get database session"""
    with Session(engine) as session:
        yield session


