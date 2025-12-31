# CLI Todo Application

A command-line based todo application with in-memory task management, built using spec-driven development principles.

## Features

- **Add Task**: Create new tasks with title and description
- **View Tasks**: Display all tasks with ID, title, description, and status
- **Update Task**: Modify task title and/or description
- **Delete Task**: Remove tasks with confirmation
- **Mark Complete/Incomplete**: Toggle task status for progress tracking

## Requirements

- Python 3.13+
- UV (package manager)

## Getting Started

### Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Or using UV
uv pip install -r requirements.txt
```

### Running the Application

```bash
# Run from project root
python -m src.main

# Or directly
python src/main.py
```

## Usage

The application presents an interactive menu:

```
1. Add Task      - Create a new task
2. View Tasks    - See all tasks in a table
3. Update Task   - Edit task details
4. Delete Task   - Remove a task (with confirmation)
5. Mark Complete/Incomplete - Toggle task status
6. Exit          - Quit the application
```

### Example Workflow

```
Select an option (1-6): 1
--- Add a New Task ---
Enter task title: Buy groceries
Enter task description (optional): milk, eggs, bread
✓ SUCCESS: Task created successfully. (ID: 1)

Select an option (1-6): 2
--- All Tasks ---
--------------------------------------------------
ID | Title        | Description            | Status
--------------------------------------------------
1  | Buy groceries| milk, eggs, bread      | ○
--------------------------------------------------

Select an option (1-6): 5
--- Mark Task Complete/Incomplete ---
Enter task ID: 1
✓ SUCCESS: Task marked as Complete.

Select an option (1-6): 6
Goodbye!
```

## Architecture

### Project Structure

```
src/
├── models/
│   └── task.py          # Task entity with validation
├── services/
│   └── task_manager.py  # Business logic (add, view, update, delete, toggle)
├── cli/
│   ├── menu.py          # User interaction menu
│   └── formatter.py     # Output formatting with colors
└── main.py              # Application entry point

tests/
├── unit/
│   ├── test_task_model.py
│   ├── test_task_manager.py
│   └── test_formatter.py
└── integration/
    └── test_end_to_end.py
```

### Layered Architecture

- **CLI Layer** (`menu.py`, `formatter.py`): User interaction and output formatting
- **Service Layer** (`task_manager.py`): Business logic and task operations
- **Data Layer** (`task.py`): Entity definition and validation

### Key Design Principles

1. **Spec-Driven Development**: Implementation strictly follows the specification
2. **Separation of Concerns**: Clear boundaries between layers (no business logic in CLI)
3. **In-Memory Storage**: No file persistence; data exists only during session
4. **Graceful Error Handling**: User-friendly messages, no exceptions exposed
5. **Clean Code**: Meaningful names, no duplication, testable functions

## Testing

Run tests with pytest:

```bash
pytest tests/
pytest tests/unit/
pytest tests/integration/
```

## Specification

See `specs/001-task-management/` for:
- `spec.md` - Detailed functional and non-functional requirements
- `plan.md` - Architecture and implementation strategy
- `tasks.md` - Atomic implementation tasks
- `data-model.md` - Entity definitions
- `quickstart.md` - Developer guide

## Status

- ✅ Specification complete and approved
- ✅ Implementation plan complete
- ✅ Task breakdown complete
- ✅ All 5 core features implemented
- ⏳ Testing in progress

## License

MIT License - Built as part of Hackathon Phase-1
