import pytest
from src.services.task_manager import TaskManager
from src.models.task import Task


class TestTaskManager:
    """Test TaskManager service."""

    def setup_method(self):
        """Set up test fixtures."""
        self.manager = TaskManager()

    def test_add_task_creates_task_with_auto_id(self):
        """Test adding a task creates it with auto-generated ID."""
        task = self.manager.add_task("Buy groceries", "milk, eggs")
        assert isinstance(task, Task)
        assert task.id == 1
        assert task.title == "Buy groceries"
        assert task.description == "milk, eggs"
        assert task.status == "Incomplete"

    def test_add_task_auto_increments_ids(self):
        """Test that consecutive add_task calls increment IDs."""
        task1 = self.manager.add_task("Task 1")
        task2 = self.manager.add_task("Task 2")
        task3 = self.manager.add_task("Task 3")
        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_add_task_rejects_empty_title(self):
        """Test that add_task rejects empty title."""
        result = self.manager.add_task("", "description")
        assert isinstance(result, dict)
        assert result["error"] == "EmptyTitleError"
        assert "cannot be empty" in result["message"]

    def test_add_task_stores_in_collection(self):
        """Test that added task is stored in collection."""
        task = self.manager.add_task("Buy groceries")
        all_tasks = self.manager.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0] == task

    def test_get_all_tasks_returns_empty_list_initially(self):
        """Test that get_all_tasks returns empty list when no tasks."""
        tasks = self.manager.get_all_tasks()
        assert isinstance(tasks, list)
        assert len(tasks) == 0

    def test_get_all_tasks_returns_all_tasks(self):
        """Test that get_all_tasks returns all added tasks."""
        self.manager.add_task("Task 1")
        self.manager.add_task("Task 2")
        self.manager.add_task("Task 3")
        tasks = self.manager.get_all_tasks()
        assert len(tasks) == 3

    def test_get_all_tasks_preserves_order(self):
        """Test that get_all_tasks returns tasks in creation order."""
        task1 = self.manager.add_task("Task 1")
        task2 = self.manager.add_task("Task 2")
        task3 = self.manager.add_task("Task 3")
        tasks = self.manager.get_all_tasks()
        assert tasks[0].id == task1.id
        assert tasks[1].id == task2.id
        assert tasks[2].id == task3.id

    def test_get_task_by_id_returns_task(self):
        """Test getting task by ID returns correct task."""
        task = self.manager.add_task("Buy groceries")
        retrieved = self.manager.get_task_by_id(1)
        assert isinstance(retrieved, Task)
        assert retrieved.id == task.id

    def test_get_task_by_id_returns_error_for_nonexistent_id(self):
        """Test that get_task_by_id returns error for missing ID."""
        result = self.manager.get_task_by_id(999)
        assert isinstance(result, dict)
        assert result["error"] == "TaskNotFound"
        assert "not found" in result["message"]
        assert "999" in result["message"]

    def test_update_task_updates_title_and_description(self):
        """Test updating both title and description."""
        self.manager.add_task("Original title", "Original description")
        result = self.manager.update_task(1, title="New title", description="New description")
        assert isinstance(result, Task)
        assert result.title == "New title"
        assert result.description == "New description"

    def test_update_task_preserves_unspecified_fields(self):
        """Test that update preserves fields not specified."""
        task = self.manager.add_task("Original title", "Original description")
        result = self.manager.update_task(1, title="New title")
        assert result.title == "New title"
        assert result.description == "Original description"

    def test_update_task_with_description_only(self):
        """Test updating description only."""
        self.manager.add_task("Original title", "Original description")
        result = self.manager.update_task(1, description="New description")
        assert result.title == "Original title"
        assert result.description == "New description"

    def test_update_task_rejects_empty_title(self):
        """Test that update rejects empty title."""
        self.manager.add_task("Original title")
        result = self.manager.update_task(1, title="")
        assert isinstance(result, dict)
        assert result["error"] == "EmptyTitleError"

    def test_update_task_returns_error_for_nonexistent_id(self):
        """Test that update returns error for missing ID."""
        result = self.manager.update_task(999, title="New title")
        assert isinstance(result, dict)
        assert result["error"] == "TaskNotFound"

    def test_delete_task_removes_task(self):
        """Test that delete_task removes the task."""
        self.manager.add_task("Task to delete")
        self.manager.delete_task(1)
        tasks = self.manager.get_all_tasks()
        assert len(tasks) == 0

    def test_delete_task_returns_deleted_task(self):
        """Test that delete_task returns the deleted task."""
        task = self.manager.add_task("Task to delete")
        result = self.manager.delete_task(1)
        assert isinstance(result, Task)
        assert result.id == task.id

    def test_delete_task_returns_error_for_nonexistent_id(self):
        """Test that delete returns error for missing ID."""
        result = self.manager.delete_task(999)
        assert isinstance(result, dict)
        assert result["error"] == "TaskNotFound"

    def test_toggle_task_status_incomplete_to_complete(self):
        """Test toggling status from Incomplete to Complete."""
        self.manager.add_task("Task", "Description")
        result = self.manager.toggle_task_status(1)
        assert isinstance(result, Task)
        assert result.status == "Complete"

    def test_toggle_task_status_complete_to_incomplete(self):
        """Test toggling status from Complete to Incomplete."""
        task = self.manager.add_task("Task")
        task.toggle_status()  # First toggle to Complete
        result = self.manager.toggle_task_status(1)
        assert result.status == "Incomplete"

    def test_toggle_task_status_returns_error_for_nonexistent_id(self):
        """Test that toggle returns error for missing ID."""
        result = self.manager.toggle_task_status(999)
        assert isinstance(result, dict)
        assert result["error"] == "TaskNotFound"

    def test_toggle_task_status_multiple_times(self):
        """Test toggling status multiple times."""
        self.manager.add_task("Task")
        result1 = self.manager.toggle_task_status(1)
        assert result1.status == "Complete"
        result2 = self.manager.toggle_task_status(1)
        assert result2.status == "Incomplete"
        result3 = self.manager.toggle_task_status(1)
        assert result3.status == "Complete"
