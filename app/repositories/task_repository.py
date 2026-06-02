from collections.abc import Sequence
from uuid import UUID

from app.models.task import TaskRecord


class TaskRepository:
    def list(self) -> Sequence[TaskRecord]:
        raise NotImplementedError

    def get(self, task_id: UUID) -> TaskRecord | None:
        raise NotImplementedError

    def add(self, task: TaskRecord) -> TaskRecord:
        raise NotImplementedError

    def remove(self, task_id: UUID) -> bool:
        raise NotImplementedError
