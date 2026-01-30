# backend/src/api/tasks.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..middleware.auth_middleware import get_current_user
from ..models.task import TaskCreate, TaskUpdate, TaskResponse
from ..services.task_service import (
    create_task, get_tasks_by_user, get_task_by_id,
    update_task, delete_task
)
from ..utils.logging_config import get_logger
from ..utils.exceptions import (
    PermissionDeniedException, ResourceNotFoundException, TodoAppException
)
from ..security import limiter, sanitize_input

router = APIRouter()
logger = get_logger(__name__)


@router.get("/{user_id}/tasks", response_model=List[TaskResponse])
@limiter.limit("30/minute")  # Rate limit for task retrieval
async def get_tasks(
    request,
    user_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get all tasks for a specific user"""
    try:
        logger.info(f"Fetching tasks for user ID: {user_id}")
        # Verify that the requested user matches the authenticated user
        if str(current_user.get("sub")) != str(user_id):
            logger.warning(f"Unauthorized access attempt to user {user_id}'s tasks by user {current_user.get('sub')}")
            raise PermissionDeniedException(
                detail="Not authorized to access these tasks"
            )

        tasks = get_tasks_by_user(db, user_id)
        logger.info(f"Retrieved {len(tasks)} tasks for user ID: {user_id}")
        return tasks
    except PermissionDeniedException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error while fetching tasks for user {user_id}: {str(e)}")
        raise TodoAppException(
            detail="Failed to fetch tasks",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@router.post("/{user_id}/tasks", response_model=TaskResponse)
@limiter.limit("20/minute")  # Rate limit for task creation
async def create_new_task(
    request,
    user_id: int,
    task_data: TaskCreate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new task for the authenticated user"""
    try:
        logger.info(f"Creating new task for user ID: {user_id}")
        # Verify that the requested user matches the authenticated user
        if str(current_user.get("sub")) != str(user_id):
            logger.warning(f"Unauthorized task creation attempt for user {user_id} by user {current_user.get('sub')}")
            raise PermissionDeniedException(
                detail="Not authorized to create tasks for this user"
            )

        # Sanitize task data
        if task_data.title:
            task_data.title = sanitize_input(task_data.title)
        if task_data.description:
            task_data.description = sanitize_input(task_data.description)

        task = create_task(db, task_data, user_id)
        logger.info(f"Successfully created task ID: {task.id} for user ID: {user_id}")
        return task
    except PermissionDeniedException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error while creating task for user {user_id}: {str(e)}")
        raise TodoAppException(
            detail="Failed to create task",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@router.get("/{user_id}/tasks/{task_id}", response_model=TaskResponse)
@limiter.limit("50/minute")  # Rate limit for individual task retrieval
async def get_specific_task(
    request,
    user_id: int,
    task_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get a specific task by ID for the authenticated user"""
    try:
        logger.info(f"Fetching task ID: {task_id} for user ID: {user_id}")
        # Verify that the requested user matches the authenticated user
        if str(current_user.get("sub")) != str(user_id):
            logger.warning(f"Unauthorized access attempt to task {task_id} by user {current_user.get('sub')}")
            raise PermissionDeniedException(
                detail="Not authorized to access this task"
            )

        task = get_task_by_id(db, task_id, user_id)
        if not task:
            logger.info(f"Task ID: {task_id} not found for user ID: {user_id}")
            raise ResourceNotFoundException(resource_type="Task", resource_id=str(task_id))

        logger.info(f"Successfully retrieved task ID: {task_id} for user ID: {user_id}")
        return task
    except PermissionDeniedException:
        raise
    except ResourceNotFoundException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error while fetching task {task_id} for user {user_id}: {str(e)}")
        raise TodoAppException(
            detail="Failed to fetch task",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@router.put("/{user_id}/tasks/{task_id}", response_model=TaskResponse)
@limiter.limit("15/minute")  # Rate limit for task updates
async def update_existing_task(
    request,
    user_id: int,
    task_id: int,
    task_update: TaskUpdate,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Update a specific task for the authenticated user"""
    try:
        logger.info(f"Updating task ID: {task_id} for user ID: {user_id}")
        # Verify that the requested user matches the authenticated user
        if str(current_user.get("sub")) != str(user_id):
            logger.warning(f"Unauthorized update attempt for task {task_id} by user {current_user.get('sub')}")
            raise PermissionDeniedException(
                detail="Not authorized to update this task"
            )

        # Sanitize task data
        if task_update.title:
            task_update.title = sanitize_input(task_update.title)
        if task_update.description:
            task_update.description = sanitize_input(task_update.description)

        task = update_task(db, task_id, task_update, user_id)
        if not task:
            logger.info(f"Task ID: {task_id} not found for user ID: {user_id}")
            raise ResourceNotFoundException(resource_type="Task", resource_id=str(task_id))

        logger.info(f"Successfully updated task ID: {task_id} for user ID: {user_id}")
        return task
    except PermissionDeniedException:
        raise
    except ResourceNotFoundException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error while updating task {task_id} for user {user_id}: {str(e)}")
        raise TodoAppException(
            detail="Failed to update task",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@router.delete("/{user_id}/tasks/{task_id}")
@limiter.limit("10/minute")  # Rate limit for task deletion
async def delete_existing_task(
    request,
    user_id: int,
    task_id: int,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Delete a specific task for the authenticated user"""
    try:
        logger.info(f"Deleting task ID: {task_id} for user ID: {user_id}")
        # Verify that the requested user matches the authenticated user
        if str(current_user.get("sub")) != str(user_id):
            logger.warning(f"Unauthorized deletion attempt for task {task_id} by user {current_user.get('sub')}")
            raise PermissionDeniedException(
                detail="Not authorized to delete this task"
            )

        success = delete_task(db, task_id, user_id)
        if not success:
            logger.info(f"Task ID: {task_id} not found for user ID: {user_id}")
            raise ResourceNotFoundException(resource_type="Task", resource_id=str(task_id))

        logger.info(f"Successfully deleted task ID: {task_id} for user ID: {user_id}")
        return {"success": True, "message": "Task deleted successfully"}
    except PermissionDeniedException:
        raise
    except ResourceNotFoundException:
        raise
    except Exception as e:
        logger.error(f"Unexpected error while deleting task {task_id} for user {user_id}: {str(e)}")
        raise TodoAppException(
            detail="Failed to delete task",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
        )