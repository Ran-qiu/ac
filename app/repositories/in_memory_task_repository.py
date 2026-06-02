from collections.abc import Sequence
from uuid import UUID

from app.models.task import TaskRecord
from app.repositories.task_repository import TaskRepository


class InMemoryTaskRepository(TaskRepository):
    def __init__(self) -> None:
        self._items: dict[UUID, TaskRecord] = {}

    def list(self) -> Sequence[TaskRecord]:
        return sorted(
            self._items.values(),
            key=lambda item: item.created_at,
            reverse=True,
        )

    def get(self, task_id: UUID) -> TaskRecord | None:
        return self._items.get(task_id)

    def add(self, task: TaskRecord) -> TaskRecord:
        self._items[task.id] = task
        return task

    def remove(self, task_id: UUID) -> bool:
        if task_id not in self._items:
            return False
        del self._items[task_id]
        return True
