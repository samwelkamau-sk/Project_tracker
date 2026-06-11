class Task:
    """Task model supporting completion status flags."""
    def __init__(self, task_id: int, title: str, is_completed: bool = False):
        self.id = task_id
        self.title = title
        self.is_completed = is_completed

    def mark_complete(self):
        self.is_completed = True

    def to_dict(self) -> dict:
        return {"id": self.id, "title": self.title, "is_completed": self.is_completed}

    def __repr__(self) -> str:
        status = "✅ Done" if self.is_completed else "⏳ Pending"
        return f"Task [{self.id}]: {self.title} ({status})"