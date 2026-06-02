from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.domain.task import TaskPriority, TaskStatus


class TaskRecord:
    def __init__(
        self,
        title: str,
        description: str,
        priority: TaskPriority,
        status: TaskStatus = TaskStatus.TODO,
    ) -> None:
        now = datetime.now(timezone.utc)
        self.id: UUID = uuid4()
        self.title = title
        self.description = description
        self.priority = priority
        self.status = status
        self.created_at = now
        self.updated_at = now

    def touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)
