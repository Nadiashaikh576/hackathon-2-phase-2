# backend/src/security.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
from starlette.requests import Request
import time
import hashlib
import secrets

# Initialize rate limiter
limiter = Limiter(key_func=get_remote_address)

# Security headers middleware
class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        response: Response = await call_next(request)
        
        # Add security headers
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Strict-Transport-Security"] = "max-age=63072000; includeSubDomains; preload"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self' http://localhost:3001 http://127.0.0.1:3001; "
            "script-src 'self' 'unsafe-inline' 'unsafe-eval' http://localhost:3001; "
            "connect-src *; img-src * data:; style-src * 'unsafe-inline';"
        )

        response.headers["Referrer-Policy"] = "no-referrer-when-downgrade"
        response.headers["Permissions-Policy"] = "geolocation=(), microphone=(), camera=()"
        
        return response

# Add CORS middleware configuration
def add_cors_middleware(app: FastAPI):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:3000",      # Common React port
            "http://localhost:3001",      # Your current config
            "http://localhost:5173",      # Vite default port
            "http://127.0.0.1:3000",
            "http://127.0.0.1:3001",
            "http://127.0.0.1:5173",
            "http://127.0.0.1:3000",
            "https://frontend-nyx8p8ejf-nadiashaikh576s-projects.vercel.app/"],  # In production, replace with specific origins
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        # Add exposed headers for auth tokens
        expose_headers=["Access-Control-Allow-Origin"]
    )

# Add security middleware to the app
def add_security_middleware(app: FastAPI):
    # Add security headers
    app.add_middleware(SecurityHeadersMiddleware)
    
    # Add rate limiting
    app.state.limiter = limiter
    app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Password validation function
def validate_password_strength(password: str) -> tuple[bool, str]:
    """
    Validates password strength based on security requirements
    Returns (is_valid, error_message)
    """
    if len(password) < 6:
        return False, "Password must be at least 6 characters long"

    if not any(c.isupper() for c in password):
        return False, "Password must contain at least one uppercase letter"

    if not any(c.islower() for c in password):
        return False, "Password must contain at least one lowercase letter"

    if not any(c.isdigit() for c in password):
        return False, "Password must contain at least one digit"

    if not any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password):
        return False, "Password must contain at least one special character"

    return True, ""

# Sanitize user inputs
def sanitize_input(input_str: str) -> str:
    """
    Basic input sanitization to prevent injection attacks
    """
    if not input_str:
        return input_str
    
    # Remove null bytes
    sanitized = input_str.replace('\x00', '')
    
    # Remove potential SQL injection characters (basic filtering)
    dangerous_chars = ["'", "\"", ";", "--", "/*", "*/", "xp_", "sp_"]
    for char in dangerous_chars:
        sanitized = sanitized.replace(char, "")
    
    return sanitized