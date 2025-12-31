import pytest
from src.models.task import Task
from datetime import datetime


class TestTaskModel:
    """Test Task entity model."""

    def test_task_creation_with_valid_inputs(self):
        """Test creating a task with valid title and description."""
        task = Task(1, "Buy groceries", "milk, eggs, bread")
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "milk, eggs, bread"
        assert task.status == "Incomplete"

    def test_task_creation_rejects_empty_title(self):
        """Test that empty title raises ValueError."""
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            Task(1, "", "description")

    def test_task_creation_rejects_whitespace_title(self):
        """Test that whitespace-only title raises ValueError."""
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            Task(1, "   ", "description")

    def test_task_creation_with_optional_description(self):
        """Test creating task without description."""
        task = Task(1, "Buy groceries")
        assert task.description == ""

    def test_task_default_status_is_incomplete(self):
        """Test that new tasks default to Incomplete status."""
        task = Task(1, "Buy groceries", "description")
        assert task.status == "Incomplete"

    def test_task_status_can_be_set_to_complete(self):
        """Test creating task with Complete status."""
        task = Task(1, "Buy groceries", "description", status="Complete")
        assert task.status == "Complete"

    def test_task_rejects_invalid_status(self):
        """Test that invalid status raises ValueError."""
        with pytest.raises(ValueError, match="Invalid status"):
            Task(1, "Buy groceries", "description", status="InProgress")

    def test_task_id_is_immutable(self):
        """Test that task ID cannot be changed."""
        task = Task(1, "Buy groceries")
        with pytest.raises(AttributeError):
            task.id = 2

    def test_task_created_at_is_immutable(self):
        """Test that created_at timestamp cannot be changed."""
        task = Task(1, "Buy groceries")
        with pytest.raises(AttributeError):
            task.created_at = datetime.utcnow()

    def test_task_update_title(self):
        """Test updating task title."""
        task = Task(1, "Buy groceries", "milk, eggs")
        task.update_title("Buy groceries and cook")
        assert task.title == "Buy groceries and cook"

    def test_task_update_title_rejects_empty(self):
        """Test that updating with empty title raises ValueError."""
        task = Task(1, "Buy groceries")
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            task.update_title("")

    def test_task_update_description(self):
        """Test updating task description."""
        task = Task(1, "Buy groceries", "milk")
        task.update_description("milk, eggs, bread")
        assert task.description == "milk, eggs, bread"

    def test_task_toggle_status_incomplete_to_complete(self):
        """Test toggling status from Incomplete to Complete."""
        task = Task(1, "Buy groceries", status="Incomplete")
        task.toggle_status()
        assert task.status == "Complete"

    def test_task_toggle_status_complete_to_incomplete(self):
        """Test toggling status from Complete to Incomplete."""
        task = Task(1, "Buy groceries", status="Complete")
        task.toggle_status()
        assert task.status == "Incomplete"

    def test_task_modified_at_updates_on_change(self):
        """Test that modified_at updates when task changes."""
        task = Task(1, "Buy groceries")
        original_modified = task.modified_at
        task.update_title("New title")
        assert task.modified_at >= original_modified

    def test_task_equality_by_id(self):
        """Test that tasks are equal if they have the same ID."""
        task1 = Task(1, "Title A")
        task2 = Task(1, "Title B")
        assert task1 == task2

    def test_task_inequality_different_ids(self):
        """Test that tasks with different IDs are not equal."""
        task1 = Task(1, "Title A")
        task2 = Task(2, "Title A")
        assert task1 != task2

    def test_task_repr(self):
        """Test task string representation."""
        task = Task(1, "Buy groceries", "milk, eggs")
        repr_str = repr(task)
        assert "Task(id=1" in repr_str
        assert "Buy groceries" in repr_str
