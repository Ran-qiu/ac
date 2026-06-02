from functools import lru_cache

from app.repositories.in_memory_task_repository import InMemoryTaskRepository
from app.services.task_service import TaskService


@lru_cache
def get_task_service() -> TaskService:
    return TaskService(repository=InMemoryTaskRepository())
