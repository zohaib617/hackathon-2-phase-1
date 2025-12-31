from typing import List
from src.models.task import Task


class Formatter:
    """Handles CLI output formatting with color support."""

    # ANSI color codes
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    RESET = '\033[0m'

    @staticmethod
    def display_success(message: str) -> None:
        """Display success message in green."""
        print(f"{Formatter.GREEN}✓ SUCCESS: {message}{Formatter.RESET}")

    @staticmethod
    def display_error(message: str) -> None:
        """Display error message in red."""
        print(f"{Formatter.RED}❌ ERROR: {message}{Formatter.RESET}")

    @staticmethod
    def display_warning(message: str) -> None:
        """Display warning message in yellow."""
        print(f"{Formatter.YELLOW}⚠ WARNING: {message}{Formatter.RESET}")

    @staticmethod
    def display_info(message: str) -> None:
        """Display info message in blue."""
        print(f"{Formatter.BLUE}ℹ INFO: {message}{Formatter.RESET}")

    @staticmethod
    def format_status(status: str) -> str:
        """Format status indicator: ✓ for Complete, ○ for Incomplete."""
        return "✓" if status == "Complete" else "○"

    @staticmethod
    def format_task_list(tasks: List[Task]) -> str:
        """Format task list as a readable table."""
        if not tasks:
            return ""

        # Calculate column widths
        id_width = max(2, max(len(str(task.id)) for task in tasks))
        title_width = max(5, min(40, max(len(task.title) for task in tasks)))
        desc_width = max(11, min(50, max(len(task.description[:50]) for task in tasks) if tasks else 11))

        # Build header
        header = f"{'ID':<{id_width}} | {'Title':<{title_width}} | {'Description':<{desc_width}} | Status"
        separator = "-" * (id_width + title_width + desc_width + 18)

        lines = [separator, header, separator]

        # Add task rows
        for task in tasks:
            status_indicator = Formatter.format_status(task.status)
            desc = task.description[:desc_width] if task.description else ""
            line = f"{task.id:<{id_width}} | {task.title:<{title_width}} | {desc:<{desc_width}} | {status_indicator}"
            lines.append(line)

        lines.append(separator)
        return "\n".join(lines)

    @staticmethod
    def display_empty_state() -> None:
        """Display empty state message when no tasks exist."""
        Formatter.display_info("No tasks yet. Add one to get started!")
