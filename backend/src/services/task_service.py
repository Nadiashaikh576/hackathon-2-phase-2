# backend/src/services/task_service.py
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from ..models.task import Task, TaskCreate, TaskUpdate, TaskResponse
from ..models.user import User
from typing import List, Optional
from datetime import datetime
from ..utils.exceptions import DatabaseException
from ..utils.cache import cache


def create_task(db: Session, task_data: TaskCreate, user_id: int) -> TaskResponse:
    """Create a new task for a user"""
    try:
        # Convert due_date string to datetime if provided
        due_date = None
        if task_data.due_date:
            due_date = datetime.fromisoformat(task_data.due_date.replace('Z', '+00:00'))

        db_task = Task(
            title=task_data.title,
            description=task_data.description,
            completed=task_data.completed,
            due_date=due_date,
            user_id=user_id
        )

        db.add(db_task)
        db.commit()
        db.refresh(db_task)

        # Convert to response model
        task_response = TaskResponse(
            id=db_task.id,
            user_id=db_task.user_id,
            title=db_task.title,
            description=db_task.description,
            completed=db_task.completed,
            due_date=str(db_task.due_date) if db_task.due_date else None,
            created_at=str(db_task.created_at),
            updated_at=str(db_task.updated_at) if db_task.updated_at else str(db_task.created_at)
        )

        # Invalidate user's task cache
        cache.delete(f"user_tasks_{user_id}")

        return task_response
    except SQLAlchemyError as e:
        raise DatabaseException(detail=f"Database error while creating task: {str(e)}")
    except ValueError as e:
        raise DatabaseException(detail=f"Invalid date format in task data: {str(e)}")
    except Exception as e:
        raise DatabaseException(detail=f"Unexpected error while creating task: {str(e)}")


def get_tasks_by_user(db: Session, user_id: int) -> List[TaskResponse]:
    """Get all tasks for a specific user with caching"""
    try:
        # Try to get from cache first
        cache_key = f"user_tasks_{user_id}"
        cached_result = cache.get(cache_key)
        if cached_result is not None:
            return cached_result

        # Query database with joined loading to reduce queries
        tasks = db.query(Task).filter(Task.user_id == user_id).all()

        result = [
            TaskResponse(
                id=task.id,
                user_id=task.user_id,
                title=task.title,
                description=task.description,
                completed=task.completed,
                due_date=str(task.due_date) if task.due_date else None,
                created_at=str(task.created_at),
                updated_at=str(task.updated_at) if task.updated_at else str(task.created_at)
            ) for task in tasks
        ]

        # Cache the result for 5 minutes
        cache.set(cache_key, result, ttl=300)

        return result
    except SQLAlchemyError as e:
        raise DatabaseException(detail=f"Database error while fetching tasks: {str(e)}")
    except Exception as e:
        raise DatabaseException(detail=f"Unexpected error while fetching tasks: {str(e)}")


def get_task_by_id(db: Session, task_id: int, user_id: int) -> Optional[TaskResponse]:
    """Get a specific task by ID for a specific user"""
    try:
        task = db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()

        if not task:
            return None

        return TaskResponse(
            id=task.id,
            user_id=task.user_id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            due_date=str(task.due_date) if task.due_date else None,
            created_at=str(task.created_at),
            updated_at=str(task.updated_at) if task.updated_at else str(task.created_at)
        )
    except SQLAlchemyError as e:
        raise DatabaseException(detail=f"Database error while fetching task: {str(e)}")
    except Exception as e:
        raise DatabaseException(detail=f"Unexpected error while fetching task: {str(e)}")


def update_task(db: Session, task_id: int, task_update: TaskUpdate, user_id: int) -> Optional[TaskResponse]:
    """Update a specific task for a user"""
    try:
        db_task = db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()

        if not db_task:
            return None

        # Update fields that are provided
        if task_update.title is not None:
            db_task.title = task_update.title
        if task_update.description is not None:
            db_task.description = task_update.description
        if task_update.completed is not None:
            db_task.completed = task_update.completed
        if task_update.due_date is not None:
            db_task.due_date = datetime.fromisoformat(task_update.due_date.replace('Z', '+00:00'))

        db.commit()
        db.refresh(db_task)

        # Invalidate user's task cache
        cache.delete(f"user_tasks_{user_id}")

        return TaskResponse(
            id=db_task.id,
            user_id=db_task.user_id,
            title=db_task.title,
            description=db_task.description,
            completed=db_task.completed,
            due_date=str(db_task.due_date) if db_task.due_date else None,
            created_at=str(db_task.created_at),
            updated_at=str(db_task.updated_at) if db_task.updated_at else str(db_task.created_at)
        )
    except SQLAlchemyError as e:
        raise DatabaseException(detail=f"Database error while updating task: {str(e)}")
    except ValueError as e:
        raise DatabaseException(detail=f"Invalid date format in task update: {str(e)}")
    except Exception as e:
        raise DatabaseException(detail=f"Unexpected error while updating task: {str(e)}")


def delete_task(db: Session, task_id: int, user_id: int) -> bool:
    """Delete a specific task for a user"""
    try:
        db_task = db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()

        if not db_task:
            return False

        db.delete(db_task)
        db.commit()

        # Invalidate user's task cache
        cache.delete(f"user_tasks_{user_id}")

        return True
    except SQLAlchemyError as e:
        raise DatabaseException(detail=f"Database error while deleting task: {str(e)}")
    except Exception as e:
        raise DatabaseException(detail=f"Unexpected error while deleting task: {str(e)}")