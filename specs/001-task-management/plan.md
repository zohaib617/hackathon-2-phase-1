# Implementation Plan: CLI Todo Application

**Branch**: `001-task-management` | **Date**: 2025-12-30 | **Spec**: [specs/001-task-management/spec.md](spec.md)

**Input**: Feature specification from `/specs/001-task-management/spec.md`

## Summary

This plan defines the architecture and implementation strategy for a Python-based CLI Todo application with in-memory task management. The application must support five core operations (Add, View, Update, Delete, Toggle Status) with graceful error handling, colored output, and deterministic behavior. The implementation follows strict layered architecture principles with clear separation between CLI, service, and data layers, ensuring no business logic in the CLI layer and supporting the project's spec-driven development mandate.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Minimal (standard library + optional color output library)
**Storage**: In-memory (no persistence beyond runtime)
**Testing**: pytest with unit and integration tests
**Target Platform**: Local CLI (cross-platform)
**Project Type**: Single CLI application (single project)
**Performance Goals**: Sub-100ms response time for all operations
**Constraints**: No external services, no file I/O, deterministic behavior required
**Scale/Scope**: Single-user, supports unlimited tasks (only limited by memory)

## Constitution Check

**GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.**

✅ **Layered Architecture (Principle II)**: Plan enforces CLI layer (input/output only), Service layer (business logic), Data layer (in-memory storage). No business logic in CLI layer.

✅ **Spec-Driven Development (Principle I)**: Plan is derived from comprehensive specification with no architectural assumptions beyond spec requirements.

✅ **In-Memory Data Model (Principle IV)**: Architecture uses in-memory storage only, no persistence or file I/O.

✅ **Task Entity Integrity (Principle V)**: Task entity design includes all required attributes (ID, title, description, status, timestamps).

✅ **Graceful Error Handling (Principle VI)**: Error handling strategy defined with user-friendly messages and no exception exposure.

✅ **User Experience Consistency (Principle III)**: CLI flow supports colored output, clear prompts, and status indicators as required.

✅ **Minimal Dependencies (Principle VII)**: Plan specifies only essential dependencies (standard library, optional color library).

✅ **Clean Code Standards (Principle VIII)**: Module breakdown and responsibility definitions support testability and maintainability.

**STATUS**: All constitution principles satisfied. Plan proceeds to Phase 1 design.

## Project Structure

### Documentation (this feature)

```text
specs/001-task-management/
├── plan.md                          # This file
├── data-model.md                    # Phase 1 output
├── quickstart.md                    # Phase 1 output
├── contracts/                       # Phase 1 output
│   ├── task_data_model.md
│   └── error_contracts.md
├── checklists/
│   └── requirements.md
└── (tasks.md will be created by /sp.tasks)
```

### Source Code Structure (Single CLI Application)

```text
src/
├── main.py                          # Entry point
├── cli/
│   ├── __init__.py
│   ├── menu.py                      # Main menu and navigation flow
│   └── formatter.py                 # Output formatting (colored messages, tables)
├── services/
│   ├── __init__.py
│   └── task_manager.py              # Task business logic (add, update, delete, status toggle)
└── models/
    ├── __init__.py
    └── task.py                      # Task entity definition

tests/
├── unit/
│   ├── test_task_model.py
│   ├── test_task_manager.py
│   └── test_formatter.py
├── integration/
│   └── test_end_to_end.py
└── contract/
    └── test_task_contracts.py

pyproject.toml                        # Project configuration
requirements.txt                      # Dependencies
README.md                             # Getting started guide
```

**Structure Decision**: Single CLI application structure (Option 1 from template). This is the simplest and most appropriate design for a single-user, in-memory CLI application. Clear module separation follows the layered architecture principle: `models/` contains data entities, `services/` contains business logic, `cli/` contains user interface, and `main.py` orchestrates initialization and menu loop.

## High-Level Architecture

### Layers and Responsibilities

#### 1. Data Layer (`models/`)

**Responsibility**: Define task entity and storage interface

- **Task Entity** (`task.py`):
  - Properties: ID (immutable), title (non-empty), description (optional), status (Complete/Incomplete), created_timestamp, modified_timestamp
  - Validation: Title cannot be empty; status must be one of two values
  - Methods: Constructor with defaults, property accessors, equality comparison

- **Task Collection** (in-memory storage):
  - Maintains list of Task instances
  - Generates unique monotonically-increasing IDs
  - No persistence mechanism; data exists only during session

#### 2. Service Layer (`services/`)

**Responsibility**: Implement task management business logic

- **TaskManager** (`task_manager.py`):
  - `add_task(title, description)` → Task object with auto-generated ID, defaults to Incomplete
  - `get_all_tasks()` → List of all Task objects in creation order
  - `get_task_by_id(task_id)` → Task object or raises TaskNotFound error
  - `update_task(task_id, title=None, description=None)` → Updated Task object, preserves unspecified fields
  - `delete_task(task_id)` → Confirms deletion, removes Task
  - `toggle_task_status(task_id)` → Toggles between Complete/Incomplete
  - Error handling: Validates task IDs, returns user-friendly error messages (not exceptions)

#### 3. CLI Layer (`cli/`)

**Responsibility**: Handle user input, display output, manage interaction flow

- **Menu** (`menu.py`):
  - Main menu loop with numbered options (1-5 for Add, View, Update, Delete, Toggle)
  - User input prompting and validation
  - Delegates to TaskManager for business logic
  - Catches errors from TaskManager and formats for user display
  - Orchestrates workflow: prompt → validate → execute service → display result

- **Formatter** (`formatter.py`):
  - `display_success(message)` → Green colored output
  - `display_error(message)` → Red colored output
  - `display_warning(message)` → Yellow colored output
  - `display_info(message)` → Blue colored output
  - `format_task_list(tasks)` → Formatted table display with ID, title, description, status
  - `display_empty_state()` → Friendly message when no tasks exist
  - Status indicators: `✓` for Complete, `○` for Incomplete

#### 4. Entry Point (`main.py`)

**Responsibility**: Bootstrap application and start main menu loop

- Instantiate TaskManager
- Display welcome message
- Enter menu loop (continues until user exits)
- Handle application-level exceptions (failsafe)

### Interaction Flow (High-Level)

1. **User launches application** → main.py initializes TaskManager and starts menu
2. **User selects operation** → menu.py displays numbered options and prompts for choice
3. **User provides input** → menu.py prompts for required data (task ID, title, description, confirmation)
4. **Menu validates and executes** → calls TaskManager method with provided data
5. **TaskManager returns result or error** → task created/updated/deleted or error message
6. **Menu formats and displays output** → uses Formatter to display colored success/error/info message
7. **Loop continues** → menu returns to main prompt for next operation

### Data Flow (Task Lifecycle)

**Creating a Task**:
1. User selects "Add Task"
2. Menu prompts for title → user enters "Buy groceries"
3. Menu prompts for description → user enters "milk, eggs, bread"
4. Menu calls TaskManager.add_task("Buy groceries", "milk, eggs, bread")
5. TaskManager creates Task object with auto-generated ID (1), status Incomplete, current timestamp
6. Task object stored in in-memory collection
7. Menu displays success message with task ID and details
8. Task appears in "View Tasks" list

**Updating a Task**:
1. User selects "Update Task"
2. Menu prompts for task ID → user enters "1"
3. TaskManager.get_task_by_id(1) retrieves task
4. Menu prompts for new title (user can skip with Enter)
5. Menu prompts for new description (user can skip with Enter)
6. Menu calls TaskManager.update_task(1, title="New Title", description=None)
7. TaskManager preserves description and updates title
8. Task modified_timestamp updated
9. Menu displays success message

**Toggling Status**:
1. User selects "Mark Complete" or "Mark Incomplete"
2. Menu prompts for task ID
3. Menu calls TaskManager.toggle_task_status(task_id)
4. TaskManager changes status and updates modified_timestamp
5. Menu displays confirmation message
6. Task list now shows updated status indicator

### Error Handling Strategy

**Error Capture Points**:

1. **CLI Input Validation** (menu.py):
   - Validates menu selection is numeric and in range 1-5
   - Validates task ID input is numeric
   - Validates title is non-empty
   - Validates confirmation input is "yes" or "no"

2. **Service Validation** (task_manager.py):
   - Validates task ID exists before operations
   - Validates title is non-empty before creating/updating
   - Returns structured error responses (not exceptions)

3. **Error Surfacing** (menu.py → formatter.py):
   - TaskManager errors converted to user-friendly messages
   - Examples: "Task not found (ID: 999). Please check the ID and try again."
   - All errors displayed with `display_error()` in red color

4. **Error Message Standards**:
   - Clearly state what went wrong
   - Suggest remediation ("Please enter a title" not "Empty string")
   - Never expose stack traces or raw exceptions
   - Use simple, non-technical language

### Dependency Strategy

**Python Standard Library Usage**:
- `datetime` for task timestamps
- `dataclasses` or simple class for Task entity
- `typing` for type hints (optional but recommended)

**Optional External Dependencies**:
- `colorama` or `termcolor` for cross-platform colored output (optional)
- Alternative: Use ANSI codes directly for simplicity

**Justification**:
- Standard library sufficient for all core functionality
- Color library is optional; application works with plain output if unavailable
- No external data storage, no HTTP clients, no ORM required
- Minimal surface area for security vulnerabilities

**Isolation Approach**:
- Color output abstracted in Formatter class
- Easy to replace color library or remove color support
- Business logic in TaskManager has zero dependency on color library
- Services layer has zero dependency on CLI layer

## Implementation Execution Order

### Phase 1: Foundation (Models & Services)

**Rationale**: Build business logic layer first, independent of CLI. Allows testing without user interaction.

1. **Define Task Entity** (`models/task.py`):
   - Task class with ID, title, description, status, timestamps
   - Validation rules: non-empty title, valid status
   - Constructor ensures consistency

2. **Implement TaskManager** (`services/task_manager.py`):
   - In-memory task storage (list-based)
   - ID generation (monotonically increasing)
   - All five operations (add, get_all, get_by_id, update, delete, toggle)
   - Error returns instead of exceptions

3. **Create Test Suite** (unit tests):
   - Test Task entity validation
   - Test TaskManager operations (happy path)
   - Test error conditions (invalid IDs, empty titles)
   - Test ID uniqueness and increment
   - Test field preservation in update operations

**Deliverable**: Fully tested, spec-compliant business logic layer. CLI-agnostic.

### Phase 2: Output Formatting (CLI Support)

**Rationale**: Implement display layer before menu interaction. Separates formatting from business logic.

1. **Implement Formatter** (`cli/formatter.py`):
   - Color output functions (success, error, warning, info)
   - Task list formatting (table display with ID, title, description, status)
   - Empty state message
   - Status indicator symbols

2. **Test Formatter** (unit tests):
   - Verify color codes applied correctly
   - Verify table formatting is readable
   - Verify empty state message

**Deliverable**: Reusable formatting layer with consistent output.

### Phase 3: User Interaction (CLI Menu)

**Rationale**: Integrate business logic with formatting. Implement menu flow and orchestration.

1. **Implement Menu** (`cli/menu.py`):
   - Main menu loop and option selection
   - Input prompts for each operation
   - Calls to TaskManager for each operation
   - Error handling and formatting
   - Implements full user flow for each user story

2. **Integration Tests**:
   - End-to-end workflow tests
   - Test each user story (add → view → update → delete → toggle)
   - Test error paths (invalid IDs, empty inputs)
   - Test edge cases (empty task list, rapid operations)

**Deliverable**: Full CLI application with user interaction.

### Phase 4: Entry Point & Documentation

**Rationale**: Create bootstrap and finalize setup.

1. **Create Entry Point** (`main.py`):
   - Initialize TaskManager
   - Display welcome message
   - Start menu loop
   - Handle application-level errors

2. **Create Project Files**:
   - `pyproject.toml` with project metadata
   - `requirements.txt` with dependencies
   - `README.md` with quick start guide

3. **Final Testing**:
   - Run full test suite
   - Manual acceptance testing for each user story
   - Verify all acceptance scenarios pass

**Deliverable**: Production-ready CLI application.

## Architectural Principles Applied

### Separation of Concerns

- **Models**: Pure data representation, no business logic, no I/O
- **Services**: Business logic only, no UI, no data storage implementation details
- **CLI**: User interaction and output formatting only, no business logic
- **Tests**: Each layer tested independently and as integrated whole

### Single Responsibility Principle

- Task class: Represent a task entity with validation
- TaskManager: Manage task lifecycle operations
- Formatter: Format and colorize output
- Menu: Handle user interaction flow

### Dependency Inversion

- Menu depends on Formatter (abstraction) not specific color library
- Menu depends on TaskManager (abstraction) not specific storage
- Easy to swap implementations without changing CLI code

### Testability

- TaskManager can be tested without CLI
- Formatter can be tested independently
- No global state or side effects
- Deterministic behavior enables unit testing

## Key Design Decisions

### Decision 1: In-Memory Task Storage

**Rationale**: Specification mandates no persistence. In-memory list is simplest, fastest, and sufficient for Phase 1.

**Alternative Rejected**: File-based storage (violates no-persistence requirement), database (overkill, adds external dependency).

### Decision 2: List-Based Task Collection

**Rationale**: Simple linear search acceptable for single-user, small task sets. Monotonically increasing ID generation trivial.

**Alternative Rejected**: Dictionary/map by ID (not needed until scale is concern; premature optimization).

### Decision 3: Error Returns vs. Exceptions

**Rationale**: Business logic returns error objects or None rather than raising exceptions. Simplifies caller code, prevents exception leak to user.

**Alternative Rejected**: Exceptions (spec requires no raw exceptions to user; error handling complex in CLI layer).

### Decision 4: Formatter Abstraction Layer

**Rationale**: Separates color output from business logic. Easy to disable colors or swap libraries.

**Alternative Rejected**: Direct color codes in menu (couples CLI to color library, harder to test).

### Decision 5: Menu as Stateless Loop

**Rationale**: Each menu iteration is independent; state managed in TaskManager only.

**Alternative Rejected**: Menu as class with state (unnecessary complexity; functional approach simpler).

## Non-Functional Requirements Addressed

| Requirement | Design Support |
|-------------|-----------------|
| Sub-100ms response | In-memory operations only; no I/O |
| Deterministic behavior | No randomness; same inputs → same outputs always |
| No exception exposure | Service layer returns errors, not exceptions |
| Colored output | Formatter layer handles all color output |
| Clear prompts | Menu.py implements user-friendly prompts |
| Status indicators | Formatter displays ✓ and ○ symbols |
| Consistent UI | All messages use Formatter functions |

## Next Steps

1. **Phase 0 Research** (if needed): Review external dependencies (color library options)
2. **Phase 1 Design**: Create detailed data-model.md and contract definitions
3. **Phase 2 Tasks**: Generate task list (`/sp.tasks`) with specific implementation steps and tests
4. **Phase 3 Implementation**: Execute tasks in order from /sp.tasks
5. **Phase 4 Testing**: Run full test suite and acceptance tests
6. **Phase 5 Review**: Code review for constitution alignment
7. **Phase 6 Commit**: Commit working implementation with clear message
