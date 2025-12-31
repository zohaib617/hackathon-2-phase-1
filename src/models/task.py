from datetime import datetime
from typing import Literal

class Task:
    """Task entity with validation and immutability for ID and created_at."""

    def __init__(self, task_id: int, title: str, description: str = None,
                 status: Literal["Complete", "Incomplete"] = "Incomplete",
                 created_at: datetime = None, modified_at: datetime = None):
        """Initialize a Task with required attributes and timestamps."""
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        if status not in ("Complete", "Incomplete"):
            raise ValueError(f"Invalid status: {status}")

        self._id = task_id
        self.title = title
        self.description = description if description is not None else ""
        self.status = status
        self._created_at = created_at or datetime.utcnow()
        self.modified_at = modified_at or datetime.utcnow()

    @property
    def id(self) -> int:
        """Task ID is immutable."""
        return self._id

    @property
    def created_at(self) -> datetime:
        """Task creation time is immutable."""
        return self._created_at

    def update_title(self, new_title: str) -> None:
        """Update task title and modification timestamp."""
        if not new_title or not new_title.strip():
            raise ValueError("Task title cannot be empty")
        self.title = new_title
        self.modified_at = datetime.utcnow()

    def update_description(self, new_description: str) -> None:
        """Update task description and modification timestamp."""
        self.description = new_description if new_description is not None else ""
        self.modified_at = datetime.utcnow()

    def toggle_status(self) -> None:
        """Toggle task status between Complete and Incomplete."""
        self.status = "Complete" if self.status == "Incomplete" else "Incomplete"
        self.modified_at = datetime.utcnow()

    def __eq__(self, other) -> bool:
        """Tasks are equal if they have the same ID."""
        if not isinstance(other, Task):
            return False
        return self.id == other.id

    def __repr__(self) -> str:
        """String representation of Task."""
        return (f"Task(id={self.id}, title='{self.title}', "
                f"description='{self.description}', status='{self.status}')")
