# backend/src/config.py
import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()

# JWT Configuration
JWT_SECRET = os.getenv("JWT_SECRET", os.getenv("BETTER_AUTH_SECRET", "your-default-secret-key-change-this"))
if len(JWT_SECRET) < 32:
    print("WARNING: JWT_SECRET should be at least 32 characters long for security.")
    print("Please set a strong secret in your environment variables.")

JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
JWT_ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("JWT_EXPIRATION_DELTA", "1440"))  # 24 hours default

# Convert minutes to timedelta for use with JWT creation
JWT_EXPIRATION_DELTA = timedelta(minutes=JWT_ACCESS_TOKEN_EXPIRE_MINUTES)

# Database Configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Application Configuration
APP_NAME = os.getenv("APP_NAME", "Todo API")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
DEBUG = os.getenv("DEBUG", "False").lower() == "true"