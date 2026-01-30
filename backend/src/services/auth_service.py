# backend/src/services/auth_service.py
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from ..models.user import User, UserCreate, UserResponse
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import Optional
from ..config import JWT_SECRET, JWT_ALGORITHM, JWT_EXPIRATION_DELTA
from ..utils.exceptions import DatabaseException, ValidationException


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against a hashed password"""
    return pwd_context.verify(plain_password, hashed_password)


def hash_password(password: str) -> str:
    """Hash a plain password"""
    return pwd_context.hash(password)


def authenticate_user(db: Session, email: str, password: str) -> Optional[User]:
    """Authenticate a user by email and password"""
    try:
        user = db.query(User).filter(User.email == email).first()
        if not user or not verify_password(password, user.password_hash):
            return None
        return user
    except SQLAlchemyError as e:
        raise DatabaseException(detail=f"Database error during authentication: {str(e)}")
    except Exception as e:
        raise DatabaseException(detail=f"Unexpected error during authentication: {str(e)}")


def create_user(db: Session, user_data: UserCreate) -> UserResponse:
    """Create a new user with hashed password"""
    try:
        # Validate input data
        if not user_data.email or '@' not in user_data.email:
            raise ValidationException(detail="Invalid email format")
        if len(user_data.password) < 6:
            raise ValidationException(detail="Password must be at least 6 characters long")
        if not user_data.name or len(user_data.name.strip()) == 0:
            raise ValidationException(detail="Name is required")

        hashed_pwd = hash_password(user_data.password)
        db_user = User(
            email=user_data.email,
            name=user_data.name,
            password_hash=hashed_pwd
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)

        # Convert to response model
        return UserResponse(
            id=db_user.id,
            email=db_user.email,
            name=db_user.name,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at
        )
    except SQLAlchemyError as e:
        raise DatabaseException(detail=f"Database error while creating user: {str(e)}")
    except ValidationException:
        raise  # Re-raise validation exceptions as they are properly handled
    except Exception as e:
        raise DatabaseException(detail=f"Unexpected error while creating user: {str(e)}")


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """Create a new access token with the provided data"""
    try:
        to_encode = data.copy()
        if expires_delta:
            expire = datetime.utcnow() + expires_delta
        else:
            expire = datetime.utcnow() + JWT_EXPIRATION_DELTA

        to_encode.update({"exp": expire})
        encoded_jwt = jwt.encode(to_encode, JWT_SECRET, algorithm=JWT_ALGORITHM)
        return encoded_jwt
    except JWTError as e:
        raise DatabaseException(detail=f"JWT encoding error: {str(e)}")
    except Exception as e:
        raise DatabaseException(detail=f"Unexpected error while creating access token: {str(e)}")