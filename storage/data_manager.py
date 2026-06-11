import os
import json
from models.user import User
from models.project import Project
from models.task import Task

class DataManager:
    """Handles serialization and deserialization across a unified transactional JSON file."""
    def __init__(self, file_path: str = "data/data.json"):
        self.file_path = file_path
        self.users = {}
        self.projects = {}
        self._ensure_directory_and_file()
        self.load_data()

    def _ensure_directory_and_file(self):
        dir_name = os.path.dirname(self.file_path)
        if dir_name and not os.path.exists(dir_name):
            os.makedirs(dir_name)
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w") as f:
                json.dump({"users": [], "projects": []}, f)

    def load_data(self):
        """Robust try-except schema to protect against corrupted state engines."""
        try:
            with open(self.file_path, "r") as f:
                raw = json.load(f)
                
                # Rehydrate Users
                for u in raw.get("users", []):
                    self.users[u["id"]] = User(u["id"], u["name"], u["role"])
                
                # Rehydrate Projects & Child Tasks
                for p in raw.get("projects", []):
                    tasks = [Task(t["id"], t["title"], t["is_completed"]) for t in p.get("tasks", [])]
                    self.projects[p["id"]] = Project(p["id"], p["title"], p["user_id"], tasks)
        except (json.JSONDecodeError, KeyError, PermissionError):
            print("[Warning] Database file malformed or unreachable. Starting fresh.")
            self.users = {}
            self.projects = {}

    def save_data(self):
        raw = {
            "users": [user.to_dict() for user in self.users.values()],
            "projects": [proj.to_dict() for proj in self.projects.values()]
        }
        with open(self.file_path, "w") as f:
            json.dump(raw, f, indent=4)

    def get_next_user_id(self) -> int:
        return max(self.users.keys(), default=0) + 1

    def get_next_project_id(self) -> int:
        return max(self.projects.keys(), default=0) + 1

    def get_next_task_id(self) -> int:
        highest = 0
        for p in self.projects.values():
            for t in p.tasks:
                if t.id > highest:
                    highest = t.id
        return highest + 1