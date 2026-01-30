# tests/unit/test_todo_service.py
import pytest
from sqlmodel import create_engine, Session, SQLModel
from backend.src.services.todo_service import (
    create_todo, get_todo_by_id, get_todos_by_user, 
    update_todo, delete_todo
)
from backend.src.models.todo import Todo, TodoCreate, TodoUpdate


# Create a test database engine
TEST_DATABASE_URL = "sqlite:///./test.db"
test_engine = create_engine(TEST_DATABASE_URL, echo=True)


@pytest.fixture(name="session")
def session_fixture():
    SQLModel.metadata.create_all(test_engine)
    with Session(test_engine) as session:
        yield session


def test_create_todo_unit(session: Session):
    """Unit test for creating a todo"""
    todo_in = TodoCreate(title="Test Todo", description="Test Description", completed=False)
    user_id = 1
    
    created_todo = create_todo(session=session, todo_in=todo_in, user_id=user_id)
    
    assert created_todo.title == "Test Todo"
    assert created_todo.description == "Test Description"
    assert created_todo.completed is False
    assert created_todo.user_id == user_id
    assert created_todo.id is not None


def test_get_todo_by_id_unit(session: Session):
    """Unit test for getting a todo by ID"""
    # First create a todo
    todo_in = TodoCreate(title="Test Todo", description="Test Description", completed=False)
    user_id = 1
    created_todo = create_todo(session=session, todo_in=todo_in, user_id=user_id)
    
    # Then retrieve it
    retrieved_todo = get_todo_by_id(session=session, todo_id=created_todo.id, user_id=user_id)
    
    assert retrieved_todo is not None
    assert retrieved_todo.id == created_todo.id
    assert retrieved_todo.title == "Test Todo"


def test_get_todos_by_user_unit(session: Session):
    """Unit test for getting todos by user"""
    user_id = 1
    
    # Create multiple todos for the user
    todo_in1 = TodoCreate(title="Test Todo 1", description="Test Description 1", completed=False)
    todo_in2 = TodoCreate(title="Test Todo 2", description="Test Description 2", completed=True)
    
    create_todo(session=session, todo_in=todo_in1, user_id=user_id)
    create_todo(session=session, todo_in=todo_in2, user_id=user_id)
    
    # Get all todos for the user
    todos = get_todos_by_user(session=session, user_id=user_id)
    
    assert len(todos) == 2
    titles = [todo.title for todo in todos]
    assert "Test Todo 1" in titles
    assert "Test Todo 2" in titles


def test_update_todo_unit(session: Session):
    """Unit test for updating a todo"""
    # First create a todo
    todo_in = TodoCreate(title="Test Todo", description="Test Description", completed=False)
    user_id = 1
    created_todo = create_todo(session=session, todo_in=todo_in, user_id=user_id)
    
    # Update the todo
    update_in = TodoUpdate(title="Updated Todo", completed=True)
    updated_todo = update_todo(session=session, todo_id=created_todo.id, user_id=user_id, todo_in=update_in)
    
    assert updated_todo is not None
    assert updated_todo.title == "Updated Todo"
    assert updated_todo.completed is True


def test_delete_todo_unit(session: Session):
    """Unit test for deleting a todo"""
    # First create a todo
    todo_in = TodoCreate(title="Test Todo", description="Test Description", completed=False)
    user_id = 1
    created_todo = create_todo(session=session, todo_in=todo_in, user_id=user_id)
    
    # Delete the todo
    success = delete_todo(session=session, todo_id=created_todo.id, user_id=user_id)
    
    assert success is True
    
    # Verify it's gone
    retrieved_todo = get_todo_by_id(session=session, todo_id=created_todo.id, user_id=user_id)
    assert retrieved_todo is None