# backend/src/main.py
from fastapi import FastAPI
from .config import APP_NAME, APP_VERSION

# Import security utilities
from .security import add_cors_middleware, add_security_middleware

# Import logging and exception utilities
from .utils.logging_config import get_logger
from .utils.exceptions import register_exception_handlers

# Initialize logger
logger = get_logger(__name__)

app = FastAPI(title=APP_NAME, version=APP_VERSION)

# Add security middleware
add_cors_middleware(app)
add_security_middleware(app)

# Register custom exception handlers
register_exception_handlers(app)

@app.get("/")
def read_root():
    logger.info("Root endpoint accessed")
    return {"message": f"Welcome to the {APP_NAME}"}


@app.get("/health")
def health_check():
    """Health check endpoint to verify the API is running"""
    logger.info("Health check endpoint accessed")
    return {"status": "healthy", "message": "API is running"}

# Include API routes
from .api import auth, todos
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(todos.router, tags=["todos"])  # No prefix needed since todos API defines its own routes

# Create database tables on startup
from .database import create_db_and_tables
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

if __name__ == "__main__":
    import uvicorn
    logger.info("Starting server on http://0.0.0.0:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)