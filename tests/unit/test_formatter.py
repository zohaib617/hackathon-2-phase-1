import pytest
from io import StringIO
import sys
from src.cli.formatter import Formatter
from src.models.task import Task


class TestFormatter:
    """Test Formatter output formatting."""

    def capture_output(self, func, *args):
        """Helper to capture printed output."""
        old_stdout = sys.stdout
        sys.stdout = mystdout = StringIO()
        func(*args)
        sys.stdout = old_stdout
        return mystdout.getvalue()

    def test_display_success_contains_success_text(self):
        """Test that success message contains SUCCESS."""
        output = self.capture_output(Formatter.display_success, "Task created")
        assert "SUCCESS" in output
        assert "Task created" in output

    def test_display_error_contains_error_text(self):
        """Test that error message contains ERROR."""
        output = self.capture_output(Formatter.display_error, "Task not found")
        assert "ERROR" in output
        assert "Task not found" in output

    def test_display_warning_contains_warning_text(self):
        """Test that warning message contains WARNING."""
        output = self.capture_output(Formatter.display_warning, "Delete this task?")
        assert "WARNING" in output
        assert "Delete this task?" in output

    def test_display_info_contains_info_text(self):
        """Test that info message contains INFO."""
        output = self.capture_output(Formatter.display_info, "No tasks yet")
        assert "INFO" in output
        assert "No tasks yet" in output

    def test_format_status_complete(self):
        """Test that Complete status returns correct indicator."""
        status = Formatter.format_status("Complete")
        assert status == "✓"

    def test_format_status_incomplete(self):
        """Test that Incomplete status returns correct indicator."""
        status = Formatter.format_status("Incomplete")
        assert status == "○"

    def test_format_task_list_with_tasks(self):
        """Test formatting task list with multiple tasks."""
        tasks = [
            Task(1, "Buy groceries", "milk, eggs", "Incomplete"),
            Task(2, "Clean house", "living room", "Complete"),
            Task(3, "Work on project", "phase 1", "Incomplete"),
        ]
        table = Formatter.format_task_list(tasks)
        assert "ID" in table
        assert "Title" in table
        assert "Description" in table
        assert "Status" in table
        assert "1" in table
        assert "Buy groceries" in table
        assert "✓" in table
        assert "○" in table

    def test_format_task_list_empty(self):
        """Test formatting empty task list returns empty string."""
        table = Formatter.format_task_list([])
        assert table == ""

    def test_format_task_list_includes_task_details(self):
        """Test that task list includes all task details."""
        tasks = [Task(1, "Buy groceries", "milk, eggs", "Incomplete")]
        table = Formatter.format_task_list(tasks)
        assert "1" in table
        assert "Buy groceries" in table
        assert "milk, eggs" in table
        assert "○" in table

    def test_format_task_list_handles_long_descriptions(self):
        """Test that task list handles long descriptions."""
        long_desc = "This is a very long description that should be truncated to fit in the table width properly"
        tasks = [Task(1, "Task", long_desc, "Incomplete")]
        table = Formatter.format_task_list(tasks)
        assert "Task" in table
        # Should contain some portion of description
        assert len(table) > 0

    def test_display_empty_state_shows_info_message(self):
        """Test that empty state displays info message."""
        output = self.capture_output(Formatter.display_empty_state)
        assert "No tasks yet" in output or "INFO" in output

    def test_format_status_with_different_cases(self):
        """Test format_status handles exact case matching."""
        assert Formatter.format_status("Complete") == "✓"
        assert Formatter.format_status("Incomplete") == "○"
        # Default to incomplete for unrecognized status
        assert Formatter.format_status("Unknown") == "○"
