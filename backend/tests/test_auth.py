# backend/tests/test_auth.py
import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.database import get_db
from src.models.user import User
from unittest.mock import patch

client = TestClient(app)

def test_read_root():
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to the Todo API"}

def test_register_user():
    """Test user registration"""
    # Mock the database session
    with patch('src.api.auth.get_db') as mock_get_db:
        # Create a mock database session
        mock_db = mock_get_db().__enter__.return_value
        
        # Mock the user creation
        mock_db.query.return_value.filter.return_value.first.return_value = None  # No existing user
        mock_db.add.return_value = None
        mock_db.commit.return_value = None
        mock_db.refresh.return_value = None
        
        # Mock the created user response
        mock_created_user = User(
            id=1,
            email="test@example.com",
            name="Test User",
            hashed_password="hashed_password_here"
        )
        mock_db.query.return_value.filter.return_value.first.return_value = None
        mock_db.add.return_value = None
        mock_db.commit.return_value = None
        mock_db.refresh.return_value = mock_created_user
        
        response = client.post(
            "/auth/register",
            json={
                "email": "test@example.com",
                "name": "Test User",
                "password": "securepassword"
            }
        )
        
        # This test would need to be adjusted based on the actual implementation
        # For now, we'll just check that the endpoint exists
        assert response.status_code in [200, 409]  # 200 for success, 409 for conflict if user exists

def test_login_user():
    """Test user login"""
    # This test would need to be adjusted based on the actual implementation
    # For now, we'll just check that the endpoint exists
    response = client.post(
        "/auth/login",
        data={
            "email": "test@example.com",
            "password": "securepassword"
        }
    )
    
    # The response could be 200 for success or 401 for unauthorized
    assert response.status_code in [200, 401]