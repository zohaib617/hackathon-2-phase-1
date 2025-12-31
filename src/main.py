#!/usr/bin/env python3
"""CLI Todo Application entry point."""

from src.services.task_manager import TaskManager
from src.cli.menu import Menu


def main():
    """Initialize and start the CLI Todo Application."""
    task_manager = TaskManager()
    menu = Menu(task_manager)
    menu.run()


if __name__ == "__main__":
    main()
