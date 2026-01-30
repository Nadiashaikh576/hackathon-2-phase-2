# backend/src/api/todos.py
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from typing import List
from ..models.todo import Todo, TodoCreate, TodoRead, TodoUpdate
from ..models.user import User
from ..services.todo_service import create_todo, get_todos_by_user, get_todo_by_id, update_todo, delete_todo
from ..middleware.auth import verify_jwt_token
from ..database import get_db


router = APIRouter(prefix="/users/{user_id}", tags=["todos"])


@router.get("/todos", response_model=List[TodoRead])
def read_todos(
    user_id: str,
    current_user: dict = Depends(verify_jwt_token),
    session: Session = Depends(get_db)
):
    """
    Retrieve todos for a specific user.
    """
    # Verify that the requested user matches the authenticated user
    if current_user.get("sub") != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to access these todos")

    todos = get_todos_by_user(session=session, user_id=user_id)
    return todos


@router.post("/todos", response_model=TodoRead)
def create_todo_item(
    user_id: str,
    todo: TodoCreate,
    current_user: dict = Depends(verify_jwt_token),
    session: Session = Depends(get_db)
):
    """
    Create a new todo for a specific user.
    """
    # Verify that the requested user matches the authenticated user
    if current_user.get("sub") != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to create todos for this user")

    db_todo = create_todo(session=session, todo_in=todo, user_id=user_id)
    return db_todo


@router.get("/todos/{todo_id}", response_model=TodoRead)
def read_todo(
    user_id: str,
    todo_id: str,
    current_user: dict = Depends(verify_jwt_token),
    session: Session = Depends(get_db)
):
    """
    Get a specific todo by ID for a specific user.
    """
    # Verify that the requested user matches the authenticated user
    if current_user.get("sub") != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this todo")

    db_todo = get_todo_by_id(session=session, todo_id=todo_id, user_id=user_id)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return db_todo


@router.put("/todos/{todo_id}", response_model=TodoRead)
def update_todo_item(
    user_id: str,
    todo_id: str,
    todo_update: TodoUpdate,
    current_user: dict = Depends(verify_jwt_token),
    session: Session = Depends(get_db)
):
    """
    Update a specific todo for a specific user.
    """
    # Verify that the requested user matches the authenticated user
    if current_user.get("sub") != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this todo")

    db_todo = update_todo(session=session, todo_id=todo_id, user_id=user_id, todo_in=todo_update)
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return db_todo


@router.delete("/todos/{todo_id}")
def delete_todo_item(
    user_id: str,
    todo_id: str,
    current_user: dict = Depends(verify_jwt_token),
    session: Session = Depends(get_db)
):
    """
    Delete a specific todo for a specific user.
    """
    # Verify that the requested user matches the authenticated user
    if current_user.get("sub") != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this todo")

    success = delete_todo(session=session, todo_id=todo_id, user_id=user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Todo deleted successfully"}