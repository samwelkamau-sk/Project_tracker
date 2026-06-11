from typing import List
from models.task import Task

class Project:
    """Project model holding collections of child Task records."""
    def __init__(self, project_id: int, title: str, user_id: int, tasks: List[Task] = None):
        self.id = project_id
        self.title = title
        self.user_id = user_id  # One-to-Many reference back to User
        self.tasks = tasks if tasks is not None else []

    def add_task(self, task: Task):
        self.tasks.append(task)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "user_id": self.user_id,
            "tasks": [task.to_dict() for task in self.tasks]
        }

    def __repr__(self) -> str:
        return f"Project [{self.id}]: '{self.title}' assigned to User {self.user_id} ({len(self.tasks)} tasks)"