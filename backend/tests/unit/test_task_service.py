# backend/tests/unit/test_task_service.py
import pytest
from unittest.mock import MagicMock, patch
from sqlalchemy.orm import Session
from datetime import datetime
from ...src.models.task import TaskCreate, TaskUpdate
from ...src.services.task_service import (
    create_task, get_tasks_by_user, get_task_by_id,
    update_task, delete_task
)


@pytest.fixture
def mock_db_session():
    """Mock database session for testing"""
    session = MagicMock(spec=Session)
    return session


def test_create_task_success(mock_db_session):
    """Test successful task creation"""
    task_data = TaskCreate(
        title="Test Task",
        description="Test Description",
        completed=False
    )
    user_id = 1
    
    # Mock the database operations
    mock_db_session.add = MagicMock()
    mock_db_session.commit = MagicMock()
    mock_db_session.refresh = MagicMock()
    
    # Mock task object returned after creation
    mock_task = MagicMock()
    mock_task.id = 1
    mock_task.user_id = user_id
    mock_task.title = "Test Task"
    mock_task.description = "Test Description"
    mock_task.completed = False
    mock_task.created_at = datetime.now()
    mock_task.updated_at = datetime.now()
    
    with patch.object(mock_db_session, 'query') as mock_query:
        # Mock the query to return our mock task after refresh
        mock_query.return_value.filter.return_value.first.return_value = mock_task
        
        # Call the function
        result = create_task(mock_db_session, task_data, user_id)
        
        # Assertions
        assert result.title == "Test Task"
        assert result.description == "Test Description"
        assert result.completed is False
        assert result.user_id == user_id
        mock_db_session.add.assert_called_once()
        mock_db_session.commit.assert_called_once()


def test_get_tasks_by_user(mock_db_session):
    """Test getting tasks for a user"""
    user_id = 1
    
    # Mock task objects
    mock_task1 = MagicMock()
    mock_task1.id = 1
    mock_task1.user_id = user_id
    mock_task1.title = "Task 1"
    mock_task1.description = "Description 1"
    mock_task1.completed = False
    mock_task1.created_at = datetime.now()
    mock_task1.updated_at = datetime.now()
    
    mock_task2 = MagicMock()
    mock_task2.id = 2
    mock_task2.user_id = user_id
    mock_task2.title = "Task 2"
    mock_task2.description = "Description 2"
    mock_task2.completed = True
    mock_task2.created_at = datetime.now()
    mock_task2.updated_at = datetime.now()
    
    with patch.object(mock_db_session, 'query') as mock_query:
        mock_query.return_value.filter.return_value.all.return_value = [mock_task1, mock_task2]
        
        # Call the function
        result = get_tasks_by_user(mock_db_session, user_id)
        
        # Assertions
        assert len(result) == 2
        assert result[0].title == "Task 1"
        assert result[1].title == "Task 2"


def test_get_task_by_id_success(mock_db_session):
    """Test getting a specific task by ID"""
    task_id = 1
    user_id = 1
    
    # Mock task object
    mock_task = MagicMock()
    mock_task.id = task_id
    mock_task.user_id = user_id
    mock_task.title = "Test Task"
    mock_task.description = "Test Description"
    mock_task.completed = False
    mock_task.created_at = datetime.now()
    mock_task.updated_at = datetime.now()
    
    with patch.object(mock_db_session, 'query') as mock_query:
        mock_query.return_value.filter.return_value.first.return_value = mock_task
        
        # Call the function
        result = get_task_by_id(mock_db_session, task_id, user_id)
        
        # Assertions
        assert result is not None
        assert result.id == task_id
        assert result.title == "Test Task"


def test_get_task_by_id_not_found(mock_db_session):
    """Test getting a task that doesn't exist"""
    task_id = 999
    user_id = 1
    
    with patch.object(mock_db_session, 'query') as mock_query:
        mock_query.return_value.filter.return_value.first.return_value = None
        
        # Call the function
        result = get_task_by_id(mock_db_session, task_id, user_id)
        
        # Assertions
        assert result is None


def test_update_task_success(mock_db_session):
    """Test updating a task successfully"""
    task_id = 1
    user_id = 1
    task_update = TaskUpdate(title="Updated Title", completed=True)
    
    # Mock task object
    mock_task = MagicMock()
    mock_task.id = task_id
    mock_task.user_id = user_id
    mock_task.title = "Updated Title"
    mock_task.description = "Original Description"
    mock_task.completed = True
    mock_task.created_at = datetime.now()
    mock_task.updated_at = datetime.now()
    
    with patch.object(mock_db_session, 'query') as mock_query:
        mock_query.return_value.filter.return_value.first.return_value = mock_task
        mock_db_session.commit = MagicMock()
        mock_db_session.refresh = MagicMock()
        
        # Call the function
        result = update_task(mock_db_session, task_id, task_update, user_id)
        
        # Assertions
        assert result is not None
        assert result.title == "Updated Title"
        assert result.completed is True
        mock_db_session.commit.assert_called_once()


def test_delete_task_success(mock_db_session):
    """Test deleting a task successfully"""
    task_id = 1
    user_id = 1
    
    # Mock task object
    mock_task = MagicMock()
    mock_task.id = task_id
    mock_task.user_id = user_id
    
    with patch.object(mock_db_session, 'query') as mock_query:
        mock_query.return_value.filter.return_value.first.return_value = mock_task
        mock_db_session.delete = MagicMock()
        mock_db_session.commit = MagicMock()
        
        # Call the function
        result = delete_task(mock_db_session, task_id, user_id)
        
        # Assertions
        assert result is True
        mock_db_session.delete.assert_called_once()
        mock_db_session.commit.assert_called_once()


def test_delete_task_not_found(mock_db_session):
    """Test deleting a task that doesn't exist"""
    task_id = 999
    user_id = 1
    
    with patch.object(mock_db_session, 'query') as mock_query:
        mock_query.return_value.filter.return_value.first.return_value = None
        
        # Call the function
        result = delete_task(mock_db_session, task_id, user_id)
        
        # Assertions
        assert result is False