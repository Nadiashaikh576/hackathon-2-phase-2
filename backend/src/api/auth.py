# backend/src/api/auth.py
from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from typing import Dict
from ..database import get_db
from ..models.user import UserCreate, UserRead
from ..services.auth_service import create_user, authenticate_user
from ..middleware.auth_middleware import create_access_token
from ..utils.logging_config import get_logger
from ..utils.exceptions import AuthException, ValidationException, TodoAppException
from ..security import limiter, validate_password_strength, sanitize_input
from pydantic import BaseModel
from fastapi import Request
from ..models.user import LoginRequest

class LoginSchema(BaseModel):
    email: str
    password: str

router = APIRouter()
logger = get_logger(__name__)


@router.post("/register", response_model=Dict[str, UserRead])
@limiter.limit("5/minute")  # Limit registration attempts
async def register(request: Request, user_data: UserCreate, db: Session = Depends(get_db)):
    """Register a new user"""
    try:
        logger.info(f"Registering new user with email: {user_data.email}")

        # Sanitize inputs
        user_data.email = sanitize_input(user_data.email)
        user_data.name = sanitize_input(user_data.name)

        # Validate password strength
        is_valid, error_msg = validate_password_strength(user_data.password)
        if not is_valid:
            logger.warning(f"Password validation failed for email: {user_data.email}")
            raise ValidationException(detail=error_msg)

        created_user = create_user(db, user_data)
        logger.info(f"Successfully registered user with ID: {created_user.id}")

        # Create access token for auto-login
        access_token_data = {"sub": str(created_user.id), "email": created_user.email}
        access_token = create_access_token(data=access_token_data)

        # Convert user to response format
        user_response = UserRead.from_orm(created_user) if hasattr(UserRead, 'from_orm') else UserRead(
            id=created_user.id,
            email=created_user.email,
            name=created_user.name,
            created_at=created_user.created_at,
            updated_at=created_user.updated_at
        )

        return {"success": True, "user": user_response, "token": access_token}
    except IntegrityError:
        logger.warning(f"Attempt to register duplicate email: {user_data.email}")
        raise AuthException(
            detail="Email already registered",
            status_code=status.HTTP_409_CONFLICT
        )
    except ValidationException as ve:
        logger.warning(f"Validation error during registration: {ve.detail}")
        raise ve
    except Exception as e:
        logger.error(f"Unexpected error during registration: {str(e)}")
        raise TodoAppException(
            detail="Registration failed",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@router.post("/login")
@limiter.limit("10/minute")  # Limit login attempts
async def login(request: Request,  data: LoginRequest, email: str,
    password: str, db: Session = Depends(get_db)):
    """Login a user and return JWT token"""
    try:
        email = sanitize_input(data.email)
        password = sanitize_input(data.password)
        logger.info(f"Login attempt for email: {email}")

        user = authenticate_user(db, email, password)
        if not user:
            logger.warning(f"Failed login attempt for email: {email}")
            import asyncio
            await asyncio.sleep(0.5)
            raise AuthException(
                detail="Incorrect email or password",
                status_code=status.HTTP_401_UNAUTHORIZED,
                headers={"WWW-Authenticate": "Bearer"},
            )

        # Create access token
        access_token_data = {"sub": str(user.id), "email": user.email}
        access_token = create_access_token(data=access_token_data)

        user_response = UserRead.from_orm(user) if hasattr(UserRead, 'from_orm') else UserRead(
            id=user.id,
            email=user.email,
            name=user.name,
            created_at=user.created_at,
            updated_at=user.updated_at
        )

        return {"success": True, "user": user_response, "token": access_token}

    except AuthException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error during login: {str(e)}")
        raise TodoAppException(
            detail="Login failed",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )



@router.post("/logout")
async def logout():
    """Logout a user"""
    # In a stateless JWT system, the logout is typically handled on the client side
    # by removing the token from storage. The server doesn't maintain session state.
    logger.info("User logout initiated")
    return {"success": True, "message": "Logged out successfully"}