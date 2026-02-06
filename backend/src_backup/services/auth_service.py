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
from ..security import validate_password_strength


# Initialize password context with bcrypt as primary, with fallback options
pwd_context = CryptContext(
    schemes=["bcrypt", "pbkdf2_sha256"],
    deprecated="auto",
    bcrypt__rounds=12,
)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against a hashed password"""
    try:
        return pwd_context.verify(plain_password, hashed_password)
    except ValueError as e:
        # Handle potential bcrypt errors during verification
        if "invalid salt" in str(e).lower() or "password cannot be longer than" in str(e).lower():
            # This might indicate a hashing issue, return False for security
            return False
        else:
            raise e


def hash_password(password: str) -> str:
    """Hash a plain password"""
    # Ensure password is under 72 bytes for bcrypt
    if isinstance(password, str):
        # Encode to bytes to measure actual byte length, not character length
        encoded_password = password.encode('utf-8')
        # Check the actual byte length and truncate if necessary
        if len(encoded_password) > 70:  # Use 70 to leave a buffer
            # Truncate to 70 bytes and decode back to string
            truncated_bytes = encoded_password[:70]
            # Decode back to string, handling any potential issues with multi-byte characters
            password = truncated_bytes.decode('utf-8', errors='ignore')

    # Double-check the length before hashing
    final_encoded = password.encode('utf-8')
    if len(final_encoded) > 70:  # Use 70 to leave a buffer
        # Last resort: force truncate to 70 bytes
        password = final_encoded[:70].decode('utf-8', errors='ignore')

    # Hash the password with error handling
    try:
        return pwd_context.hash(password)
    except ValueError as e:
        if "password cannot be longer than 72 bytes" in str(e):
            # This should not happen with our length checks, but as a final fallback:
            # Take the first 64 bytes and hash that
            safe_password = password.encode('utf-8')[:64].decode('utf-8', errors='ignore')
            return pwd_context.hash(safe_password)
        else:
            raise e  # Re-raise other ValueErrors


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
    # Validate input data
    if not user_data.email or '@' not in user_data.email:
        raise ValidationException(detail="Invalid email format")
    if not user_data.name or len(user_data.name.strip()) == 0:
        raise ValidationException(detail="Name is required")

    # Note: Password validation is done in the auth endpoint
    # to avoid duplication and ensure consistency

    try:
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