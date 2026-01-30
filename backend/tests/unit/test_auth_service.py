# backend/tests/unit/test_auth_service.py
import pytest
from unittest.mock import MagicMock, patch
from sqlalchemy.orm import Session
from ...src.models.user import UserCreate
from ...src.services.auth_service import create_user, authenticate_user, create_access_token


@pytest.fixture
def mock_db_session():
    """Mock database session for testing"""
    session = MagicMock(spec=Session)
    return session


def test_create_user_success(mock_db_session):
    """Test successful user creation"""
    user_data = UserCreate(
        email="test@example.com",
        name="Test User",
        password="SecurePassword123!"
    )
    
    # Mock the database operations
    mock_db_session.add = MagicMock()
    mock_db_session.commit = MagicMock()
    mock_db_session.refresh = MagicMock()
    
    # Mock user object returned after creation
    mock_user = MagicMock()
    mock_user.id = 1
    mock_user.email = "test@example.com"
    mock_user.name = "Test User"
    mock_user.created_at = "2023-01-01T00:00:00"
    mock_user.updated_at = "2023-01-01T00:00:00"
    
    with patch('...src.services.auth_service.hash_password', return_value='hashed_password'):
        with patch.object(mock_db_session, 'query') as mock_query:
            mock_query.return_value.filter.return_value.first.return_value = None  # No existing user
            
            # Call the function
            result = create_user(mock_db_session, user_data)
            
            # Assertions
            assert result.email == "test@example.com"
            assert result.name == "Test User"
            mock_db_session.add.assert_called_once()
            mock_db_session.commit.assert_called_once()


def test_authenticate_user_success(mock_db_session):
    """Test successful user authentication"""
    email = "test@example.com"
    password = "SecurePassword123!"
    
    # Mock user object
    mock_user = MagicMock()
    mock_user.id = 1
    mock_user.email = "test@example.com"
    mock_user.hashed_password = "hashed_password"
    
    # Mock the verify_password function to return True
    with patch('...src.services.auth_service.verify_password', return_value=True):
        with patch.object(mock_db_session, 'query') as mock_query:
            mock_query.return_value.filter.return_value.first.return_value = mock_user
            
            # Call the function
            result = authenticate_user(mock_db_session, email, password)
            
            # Assertions
            assert result is not None
            assert result.email == "test@example.com"


def test_authenticate_user_invalid_credentials(mock_db_session):
    """Test authentication with invalid credentials"""
    email = "test@example.com"
    password = "wrong_password"
    
    # Mock user object
    mock_user = MagicMock()
    mock_user.hashed_password = "hashed_password"
    
    # Mock the verify_password function to return False
    with patch('...src.services.auth_service.verify_password', return_value=False):
        with patch.object(mock_db_session, 'query') as mock_query:
            mock_query.return_value.filter.return_value.first.return_value = mock_user
            
            # Call the function
            result = authenticate_user(mock_db_session, email, password)
            
            # Assertions
            assert result is None


def test_create_access_token():
    """Test creating an access token"""
    data = {"sub": "1", "email": "test@example.com"}
    
    # Call the function
    token = create_access_token(data)
    
    # Assertions
    assert isinstance(token, str)
    assert len(token) > 0