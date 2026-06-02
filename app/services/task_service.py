from uuid import UUID

from fastapi import HTTPException, status

from app.domain.task import ALLOWED_STATUS_TRANSITIONS
from app.models.task import TaskRecord
from app.repositories.task_repository import TaskRepository
from app.schemas.task import TaskCreate, TaskOut, TaskStatusUpdate, TaskUpdate


class TaskService:
    def __init__(self, repository: TaskRepository) -> None:
        self.repository = repository

    def list_tasks(self) -> list[TaskOut]:
        return [self._to_schema(item) for item in self.repository.list()]

    def get_task(self, task_id: UUID) -> TaskOut:
        item = self.repository.get(task_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
        return self._to_schema(item)

    def create_task(self, payload: TaskCreate) -> TaskOut:
        item = TaskRecord(
            title=payload.title,
            description=payload.description,
            priority=payload.priority,
        )
        self.repository.add(item)
        return self._to_schema(item)

    def update_task(self, task_id: UUID, payload: TaskUpdate) -> TaskOut:
        item = self.repository.get(task_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

        if payload.title is not None:
            item.title = payload.title
        if payload.description is not None:
            item.description = payload.description
        if payload.priority is not None:
            item.priority = payload.priority

        item.touch()
        return self._to_schema(item)

    def update_status(self, task_id: UUID, payload: TaskStatusUpdate) -> TaskOut:
        item = self.repository.get(task_id)
        if not item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

        allowed = ALLOWED_STATUS_TRANSITIONS[item.status]
        if payload.status not in allowed and payload.status != item.status:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Invalid status transition: {item.status} -> {payload.status}",
            )

        item.status = payload.status
        item.touch()
        return self._to_schema(item)

    def delete_task(self, task_id: UUID) -> None:
        removed = self.repository.remove(task_id)
        if not removed:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")

    @staticmethod
    def _to_schema(item: TaskRecord) -> TaskOut:
        return TaskOut(
            id=item.id,
            title=item.title,
            description=item.description,
            priority=item.priority,
            status=item.status,
            created_at=item.created_at,
            updated_at=item.updated_at,
        )
