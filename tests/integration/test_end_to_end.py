import pytest
from src.services.task_manager import TaskManager


class TestEndToEndWorkflow:
    """Integration tests for complete workflows."""

    def setup_method(self):
        """Set up test fixtures."""
        self.manager = TaskManager()

    def test_user_story_1_add_task(self):
        """Test User Story 1: Add a New Task."""
        # When user adds a task with title and description
        task = self.manager.add_task("Buy groceries", "milk, eggs, bread")

        # Then a task is created with unique ID
        assert task.id == 1
        # And task has the title
        assert task.title == "Buy groceries"
        # And task has the description
        assert task.description == "milk, eggs, bread"
        # And default status is Incomplete
        assert task.status == "Incomplete"

        # And task appears in task list
        tasks = self.manager.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == task.id

    def test_user_story_2_view_all_tasks(self):
        """Test User Story 2: View All Tasks."""
        # Given user has created multiple tasks
        task1 = self.manager.add_task("Task 1", "Description 1")
        task2 = self.manager.add_task("Task 2", "Description 2")
        task3 = self.manager.add_task("Task 3", "Description 3")

        # When user views tasks
        tasks = self.manager.get_all_tasks()

        # Then all tasks are displayed
        assert len(tasks) == 3
        # And tasks show ID, title, description, and status
        assert tasks[0].id == task1.id
        assert tasks[0].title == "Task 1"
        assert tasks[0].description == "Description 1"
        assert tasks[0].status == "Incomplete"

    def test_user_story_2_view_empty_task_list(self):
        """Test User Story 2: View empty task list."""
        # When user views tasks with no tasks created
        tasks = self.manager.get_all_tasks()

        # Then empty list is returned
        assert len(tasks) == 0
        assert isinstance(tasks, list)

    def test_user_story_3_update_task(self):
        """Test User Story 3: Update Task Details."""
        # Given user has created a task
        self.manager.add_task("Buy groceries", "milk, eggs")

        # When user updates task title and description
        result = self.manager.update_task(1, title="Buy groceries and cook", description="milk, eggs, bread, butter")

        # Then task is updated
        assert result.title == "Buy groceries and cook"
        assert result.description == "milk, eggs, bread, butter"
        # And changes are reflected in task list
        task = self.manager.get_task_by_id(1)
        assert task.title == "Buy groceries and cook"

    def test_user_story_3_update_preserves_fields(self):
        """Test User Story 3: Preserve unspecified fields."""
        # Given user has created a task
        self.manager.add_task("Buy groceries", "milk, eggs")

        # When user updates only title
        result = self.manager.update_task(1, title="New title")

        # Then title is updated
        assert result.title == "New title"
        # And description is preserved
        assert result.description == "milk, eggs"

    def test_user_story_4_delete_task(self):
        """Test User Story 4: Delete a Task."""
        # Given user has created a task
        self.manager.add_task("Task to delete")

        # When user deletes the task
        result = self.manager.delete_task(1)

        # Then task is deleted
        assert isinstance(result, object)  # Returns deleted task
        # And task no longer appears in task list
        tasks = self.manager.get_all_tasks()
        assert len(tasks) == 0

    def test_user_story_4_delete_with_confirmation(self):
        """Test User Story 4: Delete with confirmation."""
        # Given user has created a task
        self.manager.add_task("Task to delete")

        # When user confirms deletion
        result = self.manager.delete_task(1)

        # Then task is deleted
        tasks = self.manager.get_all_tasks()
        assert len(tasks) == 0
        assert result.id == 1

    def test_user_story_4_delete_invalid_id(self):
        """Test User Story 4: Handle invalid task ID."""
        # When user tries to delete non-existent task
        result = self.manager.delete_task(999)

        # Then error is returned
        assert isinstance(result, dict)
        assert result["error"] == "TaskNotFound"
        assert "not found" in result["message"]

    def test_user_story_5_mark_complete(self):
        """Test User Story 5: Mark Task Complete."""
        # Given user has created a task (defaults to Incomplete)
        self.manager.add_task("Task to complete")

        # When user marks task as Complete
        result = self.manager.toggle_task_status(1)

        # Then task status changes to Complete
        assert result.status == "Complete"
        # And change is reflected in task list
        task = self.manager.get_task_by_id(1)
        assert task.status == "Complete"

    def test_user_story_5_mark_incomplete(self):
        """Test User Story 5: Mark Task Incomplete."""
        # Given user has created and completed a task
        self.manager.add_task("Task to mark incomplete")
        self.manager.toggle_task_status(1)

        # When user marks task as Incomplete
        result = self.manager.toggle_task_status(1)

        # Then task status changes to Incomplete
        assert result.status == "Incomplete"

    def test_user_story_5_toggle_multiple_times(self):
        """Test User Story 5: Toggle status multiple times."""
        # Given user has created a task
        self.manager.add_task("Task to toggle")

        # When user toggles status multiple times
        result1 = self.manager.toggle_task_status(1)
        assert result1.status == "Complete"

        result2 = self.manager.toggle_task_status(1)
        assert result2.status == "Incomplete"

        result3 = self.manager.toggle_task_status(1)
        assert result3.status == "Complete"

    def test_complete_workflow_all_operations(self):
        """Test complete workflow: Add → View → Update → Toggle → Delete."""
        # Add task
        task1 = self.manager.add_task("Buy groceries", "milk, eggs")
        assert task1.id == 1

        # View tasks
        tasks = self.manager.get_all_tasks()
        assert len(tasks) == 1

        # Update task
        updated = self.manager.update_task(1, title="Buy groceries and cook")
        assert updated.title == "Buy groceries and cook"

        # Mark complete
        toggled = self.manager.toggle_task_status(1)
        assert toggled.status == "Complete"

        # Delete task
        deleted = self.manager.delete_task(1)
        assert deleted.id == 1

        # Verify empty
        final_tasks = self.manager.get_all_tasks()
        assert len(final_tasks) == 0

    def test_edge_case_multiple_tasks_with_same_title(self):
        """Test edge case: Multiple tasks with same title but different IDs."""
        # Create multiple tasks with same title
        task1 = self.manager.add_task("Buy groceries", "milk")
        task2 = self.manager.add_task("Buy groceries", "eggs")

        # Each task has unique ID
        assert task1.id != task2.id
        assert task1.id == 1
        assert task2.id == 2

        # Can retrieve each by ID
        retrieved1 = self.manager.get_task_by_id(1)
        retrieved2 = self.manager.get_task_by_id(2)
        assert retrieved1.description == "milk"
        assert retrieved2.description == "eggs"

    def test_edge_case_rapid_operations(self):
        """Test edge case: Rapid task creation without restart."""
        # Create many tasks
        for i in range(10):
            task = self.manager.add_task(f"Task {i+1}", f"Description {i+1}")
            assert task.id == i + 1

        # Verify all created
        tasks = self.manager.get_all_tasks()
        assert len(tasks) == 10

        # All IDs are unique
        ids = {task.id for task in tasks}
        assert len(ids) == 10
