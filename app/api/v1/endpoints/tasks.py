from uuid import UUID

from fastapi import APIRouter, Depends, Response, status

from app.api.deps import get_task_service
from app.schemas.task import TaskCreate, TaskOut, TaskStatusUpdate, TaskUpdate
from app.services.task_service import TaskService

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.get("", response_model=list[TaskOut])
def list_tasks(service: TaskService = Depends(get_task_service)) -> list[TaskOut]:
    return service.list_tasks()


@router.post("", response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate, service: TaskService = Depends(get_task_service)) -> TaskOut:
    return service.create_task(payload)


@router.get("/{task_id}", response_model=TaskOut)
def get_task(task_id: UUID, service: TaskService = Depends(get_task_service)) -> TaskOut:
    return service.get_task(task_id)


@router.patch("/{task_id}", response_model=TaskOut)
def update_task(
    task_id: UUID,
    payload: TaskUpdate,
    service: TaskService = Depends(get_task_service),
) -> TaskOut:
    return service.update_task(task_id, payload)


@router.patch("/{task_id}/status", response_model=TaskOut)
def update_task_status(
    task_id: UUID,
    payload: TaskStatusUpdate,
    service: TaskService = Depends(get_task_service),
) -> TaskOut:
    return service.update_status(task_id, payload)


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: UUID, service: TaskService = Depends(get_task_service)) -> Response:
    service.delete_task(task_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
