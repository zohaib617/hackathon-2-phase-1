# Contract: Task Data Model

**Purpose**: Define the Task entity contract for service layer implementation

**Version**: 1.0 | **Date**: 2025-12-30

## Task Class Contract

### Attributes

```
id: int (immutable, auto-generated, >= 1)
title: str (non-empty, required)
description: str (optional, can be None or empty)
status: str (one of: "Complete" or "Incomplete")
created_at: datetime (immutable, UTC)
modified_at: datetime (mutable, UTC)
```

### Constructor

**Signature**: `Task(id: int, title: str, description: str, status: str, created_at: datetime, modified_at: datetime)`

**Preconditions**:
- `id` must be positive integer
- `title` must not be empty or whitespace-only
- `description` can be None or any string
- `status` must be "Complete" or "Incomplete"
- `created_at` and `modified_at` must be datetime objects in UTC

**Postconditions**:
- Task instance created with all attributes set
- `created_at` and `modified_at` set to provided values (typically now)

### Property Accessors

**Read-Only Properties** (raising error on write attempts):
- `id` - Cannot be changed after construction
- `created_at` - Cannot be changed after construction

**Read-Write Properties**:
- `title` - Can be updated (must remain non-empty)
- `description` - Can be updated (optional)
- `status` - Can be updated (must be valid value)
- `modified_at` - Automatically updated when other properties change

### Validation Methods

**validate_title(title: str) → bool | Error**
- Returns True if title is non-empty and non-whitespace
- Returns Error with message: "Task title cannot be empty" if invalid

**validate_status(status: str) → bool | Error**
- Returns True if status is "Complete" or "Incomplete"
- Returns Error with message: "Invalid status: {status}" if invalid

### Equality and Representation

**Equality**: Two Tasks are equal if they have the same ID (ID is unique identifier)

**String Representation**: Format for display purposes
```
Task(id=1, title="Buy groceries", description="milk, eggs, bread", status="Incomplete")
```

## Task Collection Contract

### TaskManager Class Contract

**Purpose**: Manage in-memory collection of Task instances

### State

```
_tasks: List[Task]              # In-memory list, ordered by creation
_next_id: int                   # Counter for next task ID (starts at 1)
```

### Methods

**add_task(title: str, description: str = None) → Task | Error**

Preconditions:
- `title` is non-empty string
- `description` is optional

Postconditions:
- New Task created with auto-generated ID
- Task status defaults to "Incomplete"
- Task timestamps set to current UTC time
- Task added to collection
- Next ID counter incremented
- Returns Task on success, Error if title invalid

Example Return:
```
Task(id=1, title="Buy groceries", description="milk, eggs, bread", status="Incomplete",
     created_at=2025-12-30T14:23:45Z, modified_at=2025-12-30T14:23:45Z)
```

**get_all_tasks() → List[Task]**

Preconditions: None

Postconditions:
- Returns all tasks in creation order
- Returns empty list if no tasks

Example Return:
```
[
  Task(id=1, ...),
  Task(id=2, ...),
  Task(id=3, ...)
]
```

**get_task_by_id(task_id: int) → Task | Error**

Preconditions:
- `task_id` is positive integer

Postconditions:
- Returns Task if found
- Returns Error if not found: "Task not found (ID: {task_id})"

Example Return (Success):
```
Task(id=1, title="Buy groceries", ...)
```

Example Return (Error):
```
{
  "error": "TaskNotFound",
  "message": "Task not found (ID: 999). Please check the ID and try again."
}
```

**update_task(task_id: int, title: str = None, description: str = None) → Task | Error**

Preconditions:
- `task_id` is positive integer
- At least one of `title` or `description` provided
- If `title` provided, it must be non-empty

Postconditions:
- Task found and looked up (error if not found)
- Title updated if provided (must be non-empty)
- Description updated if provided
- Unspecified fields preserved unchanged
- `modified_at` updated to current UTC time
- Returns updated Task on success, Error on failure

Example Call:
```
update_task(1, title="New Title")  # Description preserved
update_task(1, description="New description")  # Title preserved
update_task(1, title="New Title", description="New description")  # Both updated
```

**delete_task(task_id: int) → Task | Error**

Preconditions:
- `task_id` is positive integer

Postconditions:
- Task found and looked up (error if not found)
- Task removed from collection
- Deleted Task returned for confirmation
- ID not reused

Example Return (Success):
```
Task(id=1, title="Buy groceries", ...)  # Deleted task returned
```

**toggle_task_status(task_id: int) → Task | Error**

Preconditions:
- `task_id` is positive integer

Postconditions:
- Task found and looked up (error if not found)
- Status flipped: "Incomplete" → "Complete" or "Complete" → "Incomplete"
- `modified_at` updated to current UTC time
- Returns updated Task on success, Error on failure

Example:
```
Task with status="Incomplete" → toggle_task_status(1) → Task with status="Complete"
Task with status="Complete" → toggle_task_status(1) → Task with status="Incomplete"
```

## Error Contracts

### Error Response Format

All service methods return errors in standardized format (not exceptions):

```python
{
  "error": "ErrorType",           # Machine-readable error type
  "message": "User-friendly message"  # Displayed to user
}
```

### Standard Error Types

| Error Type | Message | When Raised |
|-----------|---------|-------------|
| `TaskNotFound` | "Task not found (ID: X). Please check the ID and try again." | Task ID doesn't exist |
| `EmptyTitleError` | "Task title cannot be empty. Please enter a title." | Title is empty or whitespace |
| `InvalidStatusError` | "Invalid status value. Must be 'Complete' or 'Incomplete'." | Status not valid |
| `InvalidInputError` | "Invalid input: {details}. Please try again." | Other validation failures |

## Usage Examples

### Example 1: Add Task

```python
task_manager = TaskManager()
result = task_manager.add_task("Buy groceries", "milk, eggs, bread")
# Result: Task(id=1, title="Buy groceries", description="milk, eggs, bread", status="Incomplete", ...)
```

### Example 2: View All Tasks

```python
tasks = task_manager.get_all_tasks()
# Returns: [Task(id=1, ...), Task(id=2, ...)]
```

### Example 3: Update Task Title

```python
result = task_manager.update_task(1, title="Buy groceries and cook")
# Result: Task(id=1, title="Buy groceries and cook", description="milk, eggs, bread", ...)
# Note: Description preserved, modified_at updated
```

### Example 4: Toggle Task Status

```python
result = task_manager.toggle_task_status(1)
# If status was "Incomplete": Result has status="Complete"
# If status was "Complete": Result has status="Incomplete"
```

### Example 5: Error Handling

```python
result = task_manager.get_task_by_id(999)
# Result: { "error": "TaskNotFound", "message": "Task not found (ID: 999). Please check the ID and try again." }

result = task_manager.add_task("", "description")
# Result: { "error": "EmptyTitleError", "message": "Task title cannot be empty. Please enter a title." }
```

## Test Coverage Requirements

- [ ] Task creation with all valid inputs
- [ ] Task ID immutability (cannot change after creation)
- [ ] created_at immutability (cannot change after creation)
- [ ] title validation (empty title rejection)
- [ ] status validation (only "Complete" or "Incomplete")
- [ ] add_task generates unique monotonically increasing IDs
- [ ] get_all_tasks returns tasks in creation order
- [ ] get_task_by_id returns correct task or error
- [ ] update_task preserves unspecified fields
- [ ] update_task validates title (if provided)
- [ ] update_task updates modified_at
- [ ] delete_task removes task from collection
- [ ] toggle_task_status flips status correctly
- [ ] Error messages are user-friendly (not technical)
- [ ] No exceptions leak from service layer
