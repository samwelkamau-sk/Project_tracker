from models.person import Person

class User(Person):
    """User class inheriting from Person, incorporating class counters."""
    def __init__(self, user_id: int, name: str, role: str):
        super().__init__(name)
        self.id = user_id
        self.role = role

    @property
    def role(self) -> str:
        return self._role

    @role.setter
    def role(self, value: str):
        if not value:
            raise ValueError("Role cannot be empty.")
        self._role = value.strip()

    def to_dict(self) -> dict:
        return {"id": self.id, "name": self.name, "role": self.role}

    def __repr__(self) -> str:
        return f"User(ID: {self.id}, Name: '{self.name}', Role: '{self.role}')"