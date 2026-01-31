from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate
from app.crud import task as crud_task
from app.crud import user as crud_user
from app.crud import client as crud_client
from app.models.task import TaskStatus

router = APIRouter()

@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    assigned_user = crud_user.get_user_by_id(db, user_id=task.assigned_to_id)
    if not assigned_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Пользователь (assigned_to) не найден"
        )
    
    creator = crud_user.get_user_by_id(db, user_id=task.created_by_id)
    if not creator:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Пользователь (created_by) не найден"
        )
    
    if task.client_id:
        client = crud_client.get_client_by_id(db, client_id=task.client_id)
        if not client:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Клиент не найден"
            )
    
    return crud_task.create_task(db=db, task=task)

@router.get("/", response_model=List[TaskResponse])
def read_tasks(
    skip: int = 0, 
    limit: int = 100,
    status: Optional[TaskStatus] = Query(None, description="Фильтр по статусу"),
    db: Session = Depends(get_db)
):
    if status:
        tasks = crud_task.get_tasks_by_status(db, status=status)
    else:
        tasks = crud_task.get_tasks(db, skip=skip, limit=limit)
    return tasks

@router.get("/user/{user_id}", response_model=List[TaskResponse])
def read_tasks_by_user(user_id: int, db: Session = Depends(get_db)):
    tasks = crud_task.get_tasks_by_user(db, user_id=user_id)
    return tasks

@router.get("/client/{client_id}", response_model=List[TaskResponse])
def read_tasks_by_client(client_id: int, db: Session = Depends(get_db)):
    tasks = crud_task.get_tasks_by_client(db, client_id=client_id)
    return tasks

@router.get("/{task_id}", response_model=TaskResponse)
def read_task(task_id: int, db: Session = Depends(get_db)):
    db_task = crud_task.get_task_by_id(db, task_id=task_id)
    if db_task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Задача не найдена"
        )
    return db_task

@router.put("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task: TaskUpdate, db: Session = Depends(get_db)):
    db_task = crud_task.update_task(db, task_id=task_id, task=task)
    if db_task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Задача не найдена"
        )
    return db_task

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    success = crud_task.delete_task(db, task_id=task_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Задача не найдена"
        )