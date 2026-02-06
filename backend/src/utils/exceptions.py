# backend/src/utils/exceptions.py
from fastapi import HTTPException, status
from typing import Optional, Dict, Any
from .logging_config import get_logger

logger = get_logger(__name__)

class TodoAppException(HTTPException):
    """
    Base exception class for the Todo application
    """
    
    def __init__(
        self,
        detail: Any = None,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        headers: Optional[Dict[str, str]] = None,
        log_error: bool = True
    ):
        super().__init__(status_code=status_code, detail=detail, headers=headers)
        
        if log_error:
            logger.error(f"TodoAppException: {status_code} - {detail}")


class AuthException(TodoAppException):
    """
    Exception raised for authentication-related errors
    """
    
    def __init__(
        self,
        detail: str = "Authentication failed",
        status_code: int = status.HTTP_401_UNAUTHORIZED,
        headers: Optional[Dict[str, str]] = None
    ):
        super().__init__(detail=detail, status_code=status_code, headers=headers)


class ValidationException(TodoAppException):
    """
    Exception raised for validation errors
    """
    
    def __init__(
        self,
        detail: str = "Validation failed",
        status_code: int = status.HTTP_422_UNPROCESSABLE_ENTITY
    ):
        super().__init__(detail=detail, status_code=status_code)


class ResourceNotFoundException(TodoAppException):
    """
    Exception raised when a requested resource is not found
    """
    
    def __init__(
        self,
        resource_type: str = "Resource",
        resource_id: Optional[str] = None
    ):
        detail = f"{resource_type} not found"
        if resource_id:
            detail += f": {resource_id}"
            
        super().__init__(detail=detail, status_code=status.HTTP_404_NOT_FOUND)


class PermissionDeniedException(TodoAppException):
    """
    Exception raised when a user doesn't have permission to access a resource
    """
    
    def __init__(
        self,
        detail: str = "Permission denied"
    ):
        super().__init__(detail=detail, status_code=status.HTTP_403_FORBIDDEN)


class DatabaseException(TodoAppException):
    """
    Exception raised for database-related errors
    """
    
    def __init__(
        self,
        detail: str = "Database operation failed",
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR
    ):
        super().__init__(detail=detail, status_code=status_code)


from fastapi.responses import JSONResponse

# Exception handlers for FastAPI
def register_exception_handlers(app):
    """
    Register custom exception handlers with the FastAPI app
    """

    @app.exception_handler(TodoAppException)
    async def handle_todo_app_exception(request, exc: TodoAppException):
        logger.error(f"TodoAppException at {request.url.path}: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail}
        )

    @app.exception_handler(AuthException)
    async def handle_auth_exception(request, exc: AuthException):
        logger.warning(f"AuthException at {request.url.path}: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail}
        )

    @app.exception_handler(ValidationException)
    async def handle_validation_exception(request, exc: ValidationException):
        logger.warning(f"ValidationException at {request.url.path}: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail}
        )

    @app.exception_handler(ResourceNotFoundException)
    async def handle_resource_not_found_exception(request, exc: ResourceNotFoundException):
        logger.info(f"ResourceNotFoundException at {request.url.path}: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail}
        )

    @app.exception_handler(PermissionDeniedException)
    async def handle_permission_denied_exception(request, exc: PermissionDeniedException):
        logger.warning(f"PermissionDeniedException at {request.url.path}: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail}
        )

    @app.exception_handler(DatabaseException)
    async def handle_database_exception(request, exc: DatabaseException):
        logger.error(f"DatabaseException at {request.url.path}: {exc.detail}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.detail}
        )