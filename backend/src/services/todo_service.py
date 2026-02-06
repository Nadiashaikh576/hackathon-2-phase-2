from sqlmodel import Session, select
from ..models.todo import Todo, TodoCreate, TodoUpdate
from typing import List, Optional


def create_todo(*, session: Session, todo_in: TodoCreate, user_id: str) -> Todo:
    """
    Create a new todo item for a user
    """
    todo_dict = todo_in.model_dump()  # Changed from dict() to model_dump() for Pydantic v2 compatibility
    todo_dict['user_id'] = user_id
    todo = Todo(**todo_dict)
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo


def get_todo_by_id(*, session: Session, todo_id: str, user_id: str) -> Optional[Todo]:
    """
    Get a specific todo by ID for a specific user
    """
    statement = select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
    todo = session.exec(statement).first()
    return todo


def get_todos_by_user(*, session: Session, user_id: str) -> List[Todo]:
    """
    Get all todos for a specific user
    """
    statement = select(Todo).where(Todo.user_id == user_id)
    todos = session.exec(statement).all()
    return todos


def update_todo(*, session: Session, todo_id: str, user_id: str, todo_in: TodoUpdate) -> Optional[Todo]:
    """
    Update a specific todo for a user
    """
    todo = get_todo_by_id(session=session, todo_id=todo_id, user_id=user_id)
    if not todo:
        return None

    update_data = todo_in.model_dump(exclude_unset=True)  # Changed from dict() to model_dump() for Pydantic v2 compatibility
    for field, value in update_data.items():
        setattr(todo, field, value)

    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo


def delete_todo(*, session: Session, todo_id: str, user_id: str) -> bool:
    """
    Delete a specific todo for a user
    """
    todo = get_todo_by_id(session=session, todo_id=todo_id, user_id=user_id)
    if not todo:
        return False

    session.delete(todo)
    session.commit()
    return True