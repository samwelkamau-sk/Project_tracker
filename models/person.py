class Person:
    """Base class demonstrating inheritance and encapsulation."""
    def __init__(self, name: str):
        self.name = name

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not value or not isinstance(value, str):
            raise ValueError("Name must be a valid, non-empty string.")
        self._name = value.strip()