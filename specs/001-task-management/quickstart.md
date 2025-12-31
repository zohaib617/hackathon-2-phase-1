# Quickstart: CLI Todo Application Implementation

**Purpose**: Guide for developers implementing the CLI Todo Application based on plan.md and data-model.md

**Prerequisites**: Python 3.13+, knowledge of specification (spec.md) and plan (plan.md)

## Project Setup

### 1. Create Project Structure

```text
src/
├── main.py
├── cli/
│   ├── __init__.py
│   ├── menu.py
│   └── formatter.py
├── services/
│   ├── __init__.py
│   └── task_manager.py
└── models/
    ├── __init__.py
    └── task.py

tests/
├── unit/
│   ├── test_task_model.py
│   ├── test_task_manager.py
│   └── test_formatter.py
├── integration/
│   └── test_end_to_end.py
└── contract/
    └── test_task_contracts.py

pyproject.toml
requirements.txt
README.md
.gitignore
```

### 2. Configure Project Metadata

**pyproject.toml**:
- Project name: `cli-todo-app`
- Version: `0.1.0`
- Python requirement: `>= 3.13`
- Optional dependencies: `colorama` (for colored output)

**requirements.txt**:
- `pytest>=7.0` (testing)
- `colorama>=0.4.6` (optional, for colored output)

## Implementation Order

### Phase 1: Models (Foundation)

**File**: `src/models/task.py`

Define Task class with:
- Attributes: id, title, description, status, created_at, modified_at
- Validation methods for title (non-empty) and status (Complete/Incomplete)
- Property accessors with immutability enforcement for id and created_at
- Constructor that sets timestamps

**Test Coverage**:
- Task creation with valid inputs
- Empty title rejection
- Default status is Incomplete
- ID immutability
- Timestamp invariants (created_at ≤ modified_at)

### Phase 2: Services (Business Logic)

**File**: `src/services/task_manager.py`

Define TaskManager class with:
- In-memory task storage (list)
- ID counter for monotonic generation
- Five core methods: add_task, get_all_tasks, get_task_by_id, update_task, delete_task, toggle_task_status
- Error returns (not exceptions) for invalid operations
- Timestamp updates on modifications

**Key Methods**:

```
add_task(title, description) → Task
  - Validates title not empty
  - Generates next ID
  - Creates Task with current timestamp
  - Returns Task or error

get_all_tasks() → List[Task]
  - Returns all tasks in creation order
  - Returns empty list if no tasks

get_task_by_id(task_id) → Task or Error
  - Looks up task by ID
  - Returns error if not found

update_task(task_id, title=None, description=None) → Task or Error
  - Validates title (if provided)
  - Updates only specified fields
  - Updates modified_at timestamp
  - Returns updated Task or error

delete_task(task_id) → Task or Error
  - Looks up task (error if not found)
  - Removes from collection
  - Returns deleted Task or error

toggle_task_status(task_id) → Task or Error
  - Looks up task (error if not found)
  - Flips status: Incomplete ↔ Complete
  - Updates modified_at timestamp
  - Returns updated Task or error
```

**Test Coverage**:
- Each method with valid inputs
- Each method with invalid inputs (missing IDs, empty titles)
- ID uniqueness and monotonic increment
- Field preservation in update (unspecified fields unchanged)
- Status toggle correctness
- Timestamp updates
- Error message clarity

### Phase 3: CLI Formatting

**File**: `src/cli/formatter.py`

Define Formatter class with methods for:
- `display_success(message)` - Green colored text
- `display_error(message)` - Red colored text
- `display_warning(message)` - Yellow colored text
- `display_info(message)` - Blue colored text
- `format_task_list(tasks)` - Table with ID | Title | Description | Status
- `display_empty_state()` - "No tasks yet. Add one to get started!"
- `format_status(status)` - ✓ for Complete, ○ for Incomplete

**Design Considerations**:
- Use colorama or ANSI codes (decide based on platform support)
- Ensure table formatting is readable (proper spacing, alignment)
- Status symbols consistent throughout application
- All messages come through Formatter (no direct print() calls from other modules)

**Test Coverage**:
- Each color function produces correct output
- Table formatting with various task counts (0, 1, many)
- Empty state message display
- Status indicator symbols correct

### Phase 4: CLI Menu

**File**: `src/cli/menu.py`

Define Menu class with:
- Main menu loop displaying numbered options
- Input prompts for each operation
- Integration with TaskManager and Formatter
- Error handling (catches TaskManager errors, formats for display)

**Menu Options** (numbered 1-5):
1. Add Task
   - Prompt: "Enter task title: "
   - Prompt: "Enter task description (optional): "
   - Call: TaskManager.add_task(title, description)
   - Display: Success message with task ID

2. View Tasks
   - Call: TaskManager.get_all_tasks()
   - Display: Formatter.format_task_list(tasks) or empty state

3. Update Task
   - Prompt: "Enter task ID: "
   - Prompt: "Enter new title (press Enter to skip): "
   - Prompt: "Enter new description (press Enter to skip): "
   - Call: TaskManager.update_task(task_id, title, description)
   - Display: Success or error message

4. Delete Task
   - Prompt: "Enter task ID: "
   - Prompt: "Confirm deletion? (yes/no): "
   - Call: TaskManager.delete_task(task_id)
   - Display: Confirmation or error message

5. Exit
   - Break menu loop
   - Display goodbye message

6. Invalid Option
   - Display error message
   - Re-show menu

**Input Validation** (Menu level):
- Menu selection is numeric 1-6
- Task ID is numeric (if entered)
- Confirmation is "yes" or "no" (if required)
- Title not empty (if user provides new title)

**Error Handling** (Menu → Formatter):
- TaskManager returns error → Menu formats with display_error()
- Invalid input → Menu prompts again with display_warning()
- Successful operation → Menu displays with display_success()
- Status changes → Menu displays with display_info()

**Test Coverage**:
- Each menu option executes correctly
- Invalid menu selections handled gracefully
- Error messages formatted and displayed
- Success messages formatted and displayed
- Menu loop continues until exit
- Integration with TaskManager verified

### Phase 5: Entry Point

**File**: `src/main.py`

Bootstrap application:
- Import TaskManager, Menu, Formatter
- Create TaskManager instance
- Display welcome message
- Create Menu instance and start loop
- Handle application-level exceptions

**Application Flow**:
```
main.py
  ↓
Create TaskManager (in-memory storage)
  ↓
Display "Welcome to Todo App!"
  ↓
Create Menu and start loop
  ↓
Menu.run() (loops until exit)
  ↓
Display "Goodbye!"
  ↓
Exit
```

## Integration Testing

After implementation, run end-to-end tests verifying:

1. **Add Task Workflow** (User Story 1):
   - Add new task with title and description
   - Verify task appears in list with unique ID and Incomplete status

2. **View Tasks Workflow** (User Story 2):
   - View empty list (no tasks created)
   - Add tasks and view updated list
   - Verify formatting and status indicators

3. **Update Task Workflow** (User Story 3):
   - Create task
   - Update title only (description preserved)
   - Update description only (title preserved)
   - Verify changes reflected in list

4. **Delete Task Workflow** (User Story 4):
   - Create task
   - Delete with confirmation
   - Verify task removed from list
   - Try delete with invalid ID (error handled)

5. **Toggle Status Workflow** (User Story 5):
   - Create task (Incomplete by default)
   - Toggle to Complete (verify indicator changes)
   - Toggle back to Incomplete
   - Verify multiple toggles work correctly

6. **Error Cases**:
   - Invalid task ID (error message displayed)
   - Empty title (rejected and re-prompted)
   - Invalid menu selection (error and retry)
   - Non-numeric input where ID expected (error handled)

## Code Quality Checklist

Before submission, verify:

- [ ] No business logic in CLI layer (all in services)
- [ ] No UI code in services (all in cli/formatter)
- [ ] All error messages user-friendly (no exceptions shown)
- [ ] Task IDs are unique and monotonically increasing
- [ ] Empty title rejected on add and update
- [ ] Description is optional (empty ok)
- [ ] Status can toggle between Complete/Incomplete
- [ ] Timestamps immutable (created_at) or updated (modified_at)
- [ ] All user stories testable independently
- [ ] Edge cases handled (empty list, invalid IDs, etc.)
- [ ] Code follows clean code standards (meaningful names, no duplication)
- [ ] Tests pass (unit, integration, contract)
- [ ] No commented-out code
- [ ] Colored output displays correctly (or fallback to plain if color unavailable)

## Key Files to Reference

- `spec.md` - Functional specification and acceptance criteria
- `plan.md` - Architecture and high-level design
- `data-model.md` - Entity definitions and validation rules
- `.specify/memory/constitution.md` - Project governing principles
