from typing import List, Union, Dict, Any
from src.models.task import Task


class TaskManager:
    """Manages in-memory task storage and operations."""

    def __init__(self):
        """Initialize TaskManager with empty task storage."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str, description: str = None) -> Union[Task, Dict[str, Any]]:
        """Add a new task with auto-generated ID and Incomplete status."""
        try:
            task = Task(
                task_id=self._next_id,
                title=title,
                description=description,
                status="Incomplete"
            )
            self._tasks.append(task)
            self._next_id += 1
            return task
        except ValueError as e:
            return {"error": "EmptyTitleError", "message": str(e)}

    def get_all_tasks(self) -> List[Task]:
        """Return all tasks in creation order."""
        return self._tasks[:]

    def get_task_by_id(self, task_id: int) -> Union[Task, Dict[str, Any]]:
        """Retrieve a task by ID."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return {
            "error": "TaskNotFound",
            "message": f"Task not found (ID: {task_id}). Please check the ID and try again."
        }

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Union[Task, Dict[str, Any]]:
        """Update task title and/or description by ID."""
        result = self.get_task_by_id(task_id)
        if isinstance(result, dict) and "error" in result:
            return result

        task = result
        try:
            if title is not None:
                task.update_title(title)
            if description is not None:
                task.update_description(description)
            return task
        except ValueError as e:
            return {"error": "ValidationError", "message": str(e)}

    def delete_task(self, task_id: int) -> Union[Task, Dict[str, Any]]:
        """Delete a task by ID."""
        result = self.get_task_by_id(task_id)
        if isinstance(result, dict) and "error" in result:
            return result

        task = result
        self._tasks.remove(task)
        return task

    def toggle_task_status(self, task_id: int) -> Union[Task, Dict[str, Any]]:
        """Toggle task status between Complete and Incomplete."""
        result = self.get_task_by_id(task_id)
        if isinstance(result, dict) and "error" in result:
            return result

        task = result
        task.toggle_status()
        return task
