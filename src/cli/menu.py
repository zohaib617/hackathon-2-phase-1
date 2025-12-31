from src.services.task_manager import TaskManager
from src.cli.formatter import Formatter


class Menu:
    """Manages CLI menu interaction and user flows."""

    def __init__(self, task_manager: TaskManager):
        """Initialize Menu with TaskManager instance."""
        self.task_manager = task_manager
        self.formatter = Formatter()

    def run(self) -> None:
        """Main menu loop."""
        print("\n" + "="*50)
        print("Welcome to the CLI Todo Application!")
        print("="*50 + "\n")

        while True:
            self.display_menu()
            choice = input("\nSelect an option (1-6): ").strip()

            if choice == "1":
                self.add_task_flow()
            elif choice == "2":
                self.view_tasks_flow()
            elif choice == "3":
                self.update_task_flow()
            elif choice == "4":
                self.delete_task_flow()
            elif choice == "5":
                self.toggle_status_flow()
            elif choice == "6":
                print("\nGoodbye!\n")
                break
            else:
                self.formatter.display_error("Invalid menu selection. Please enter a number between 1 and 6.")

    def display_menu(self) -> None:
        """Display main menu options."""
        print("\n" + "-"*50)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete/Incomplete")
        print("6. Exit")
        print("-"*50)

    def add_task_flow(self) -> None:
        """Handle add task user flow."""
        print("\n--- Add a New Task ---")
        title = input("Enter task title: ").strip()

        if not title:
            self.formatter.display_error("Task title cannot be empty. Please enter a title.")
            return

        description = input("Enter task description (optional): ").strip()

        result = self.task_manager.add_task(title, description)

        if isinstance(result, dict) and "error" in result:
            self.formatter.display_error(result["message"])
        else:
            self.formatter.display_success(f"Task created successfully. (ID: {result.id})")

    def view_tasks_flow(self) -> None:
        """Handle view tasks user flow."""
        print("\n--- All Tasks ---")
        tasks = self.task_manager.get_all_tasks()

        if not tasks:
            self.formatter.display_empty_state()
        else:
            table = self.formatter.format_task_list(tasks)
            print(table)

    def update_task_flow(self) -> None:
        """Handle update task user flow."""
        print("\n--- Update Task ---")
        task_id_str = input("Enter task ID: ").strip()

        try:
            task_id = int(task_id_str)
        except ValueError:
            self.formatter.display_error("Invalid input: task ID must be a whole number. Please try again.")
            return

        new_title = input("Enter new title (press Enter to skip): ").strip()
        new_description = input("Enter new description (press Enter to skip): ").strip()

        result = self.task_manager.update_task(
            task_id,
            title=new_title if new_title else None,
            description=new_description if new_description else None
        )

        if isinstance(result, dict) and "error" in result:
            self.formatter.display_error(result["message"])
        else:
            self.formatter.display_success("Task updated successfully.")

    def delete_task_flow(self) -> None:
        """Handle delete task user flow."""
        print("\n--- Delete Task ---")
        task_id_str = input("Enter task ID: ").strip()

        try:
            task_id = int(task_id_str)
        except ValueError:
            self.formatter.display_error("Invalid input: task ID must be a whole number. Please try again.")
            return

        confirmation = input("Confirm deletion? (yes/no): ").strip().lower()

        if confirmation not in ("yes", "y"):
            self.formatter.display_info("Deletion cancelled.")
            return

        result = self.task_manager.delete_task(task_id)

        if isinstance(result, dict) and "error" in result:
            self.formatter.display_error(result["message"])
        else:
            self.formatter.display_success("Task deleted successfully.")

    def toggle_status_flow(self) -> None:
        """Handle toggle task status user flow."""
        print("\n--- Mark Task Complete/Incomplete ---")
        task_id_str = input("Enter task ID: ").strip()

        try:
            task_id = int(task_id_str)
        except ValueError:
            self.formatter.display_error("Invalid input: task ID must be a whole number. Please try again.")
            return

        result = self.task_manager.toggle_task_status(task_id)

        if isinstance(result, dict) and "error" in result:
            self.formatter.display_error(result["message"])
        else:
            status_text = "Complete" if result.status == "Complete" else "Incomplete"
            self.formatter.display_success(f"Task marked as {status_text}.")
