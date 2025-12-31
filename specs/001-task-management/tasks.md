---
description: "Implementation tasks for CLI Todo Application"
---

# Tasks: CLI Todo Application

**Input**: Design documents from `/specs/001-task-management/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, quickstart.md, contracts/

**Tests**: Test tasks are OPTIONAL in this specification. Focus is on implementation with full test coverage for each task as acceptance criteria.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4, US5)
- Include exact file paths in descriptions

## Implementation Strategy

**MVP Scope**: Complete User Story 1 (Add Task) first. This delivers core functionality end-to-end.

**Incremental Delivery**:
1. **MVP (US1)**: Add Task - Core feature demonstrates full stack
2. **Enhancement 1 (US2)**: View Tasks - Display management
3. **Enhancement 2 (US3)**: Update Task - Edit functionality
4. **Enhancement 3 (US4)**: Delete Task - Cleanup capability
5. **Enhancement 4 (US5)**: Toggle Status - Progress tracking

**Parallelization**: Within each user story, models and services for that story can be parallelized.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

**Deliverable**: Complete project structure with all directories, configuration, and dependencies

- [ ] T001 Create project directory structure (src/, tests/, specs/)
- [ ] T002 Create pyproject.toml with project metadata and UV dependency configuration
- [ ] T003 Create requirements.txt with pytest and optional colorama dependency
- [ ] T004 Create __init__.py files in src/models/, src/services/, src/cli/ directories
- [ ] T005 Create .gitignore file for Python project
- [ ] T006 Create README.md with project description and getting started instructions

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

- [ ] T007 [P] Create base Task model structure in src/models/task.py with ID, title, description, status, timestamps
- [ ] T008 [P] Implement Task validation in src/models/task.py (non-empty title, valid status)
- [ ] T009 Implement TaskManager class in src/services/task_manager.py with in-memory storage
- [ ] T010 Implement TaskManager.add_task() method with ID generation and default status
- [ ] T011 [P] Create Formatter class in src/cli/formatter.py with color output methods (success, error, warning, info)
- [ ] T012 [P] Implement Formatter task list formatting method (format_task_list) with table display
- [ ] T013 [P] Implement Formatter empty state message method
- [ ] T014 [P] Implement Formatter status indicator method (✓ for Complete, ○ for Incomplete)
- [ ] T015 Create Menu class in src/cli/menu.py with main menu loop structure
- [ ] T016 Create main.py entry point that initializes TaskManager and starts menu loop

---

## Phase 3: User Story 1 - Add a New Task (Priority: P1) 🎯 MVP

**Goal**: Users can quickly capture tasks with title and description. Application automatically assigns unique ID and defaults status to Incomplete.

**Independent Test**: Launch app → Select Add Task → Enter title and description → Verify task appears in list with unique ID and Incomplete status → Exit

### Implementation for User Story 1

- [ ] T017 [US1] Implement TaskManager.add_task() return value handling in src/services/task_manager.py
- [ ] T018 [P] [US1] Implement Menu.add_task_flow() user prompts in src/cli/menu.py (title and description)
- [ ] T019 [US1] Implement Menu.add_task_flow() input validation (reject empty titles)
- [ ] T020 [US1] Implement Menu.add_task_flow() integration with TaskManager.add_task()
- [ ] T021 [US1] Implement Menu.add_task_flow() success message display via Formatter
- [ ] T022 [US1] Test Task creation with valid title and description (unit test in tests/unit/test_task_model.py)
- [ ] T023 [US1] Test Task ID auto-generation and uniqueness (unit test in tests/unit/test_task_manager.py)
- [ ] T024 [US1] Test TaskManager.add_task() success case (unit test in tests/unit/test_task_manager.py)
- [ ] T025 [US1] Test TaskManager.add_task() empty title rejection (unit test in tests/unit/test_task_manager.py)
- [ ] T026 [US1] Test Menu.add_task_flow() end-to-end (integration test in tests/integration/test_end_to_end.py)
- [ ] T027 [US1] Verify User Story 1 acceptance scenarios (all 4 Given-When-Then scenarios pass)

**Checkpoint**: At this point, User Story 1 (Add Task) should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Users see an overview of all tasks with ID, title, description, and status. Empty state message shown when no tasks exist.

**Independent Test**: Launch app → Add tasks → Select View Tasks → Verify all tasks displayed with correct formatting → Test empty state by clearing all tasks

### Implementation for User Story 2

- [ ] T028 [P] [US2] Implement TaskManager.get_all_tasks() method in src/services/task_manager.py
- [ ] T029 [P] [US2] Implement Menu.view_tasks_flow() in src/cli/menu.py
- [ ] T030 [US2] Implement Menu.view_tasks_flow() integration with TaskManager.get_all_tasks()
- [ ] T031 [US2] Implement Menu.view_tasks_flow() display using Formatter.format_task_list()
- [ ] T032 [US2] Implement Menu.view_tasks_flow() empty state handling via Formatter.display_empty_state()
- [ ] T033 [US2] Test TaskManager.get_all_tasks() returns all tasks in creation order (unit test in tests/unit/test_task_manager.py)
- [ ] T034 [US2] Test TaskManager.get_all_tasks() returns empty list when no tasks (unit test in tests/unit/test_task_manager.py)
- [ ] T035 [US2] Test Formatter.format_task_list() with multiple tasks (unit test in tests/unit/test_formatter.py)
- [ ] T036 [US2] Test Formatter.format_task_list() with no tasks (unit test in tests/unit/test_formatter.py)
- [ ] T037 [US2] Test Menu.view_tasks_flow() display formatting (integration test in tests/integration/test_end_to_end.py)
- [ ] T038 [US2] Verify User Story 2 acceptance scenarios (all 4 Given-When-Then scenarios pass)

**Checkpoint**: At this point, User Story 2 (View Tasks) should be fully functional and testable independently

---

## Phase 5: User Story 3 - Update Task Details (Priority: P1)

**Goal**: Users can change task title and/or description by ID. Unspecified fields are preserved. Invalid IDs rejected gracefully.

**Independent Test**: Create task → Select Update Task → Enter ID and new details → Verify changes reflected → Test field preservation → Test invalid ID handling

### Implementation for User Story 3

- [ ] T039 [P] [US3] Implement TaskManager.get_task_by_id() method in src/services/task_manager.py with error handling
- [ ] T040 [P] [US3] Implement TaskManager.update_task() method in src/services/task_manager.py with field preservation
- [ ] T041 [P] [US3] Implement Menu.update_task_flow() user prompts in src/cli/menu.py (ID, new title, new description)
- [ ] T042 [US3] Implement Menu.update_task_flow() input validation (task ID numeric, title non-empty if provided)
- [ ] T043 [US3] Implement Menu.update_task_flow() integration with TaskManager.update_task()
- [ ] T044 [US3] Implement Menu.update_task_flow() success and error message display via Formatter
- [ ] T045 [US3] Test TaskManager.get_task_by_id() success case (unit test in tests/unit/test_task_manager.py)
- [ ] T046 [US3] Test TaskManager.get_task_by_id() error case for non-existent ID (unit test in tests/unit/test_task_manager.py)
- [ ] T047 [US3] Test TaskManager.update_task() with title only (unit test in tests/unit/test_task_manager.py)
- [ ] T048 [US3] Test TaskManager.update_task() with description only (unit test in tests/unit/test_task_manager.py)
- [ ] T049 [US3] Test TaskManager.update_task() with both title and description (unit test in tests/unit/test_task_manager.py)
- [ ] T050 [US3] Test TaskManager.update_task() field preservation (unit test in tests/unit/test_task_manager.py)
- [ ] T051 [US3] Test TaskManager.update_task() error case for non-existent ID (unit test in tests/unit/test_task_manager.py)
- [ ] T052 [US3] Test Menu.update_task_flow() end-to-end (integration test in tests/integration/test_end_to_end.py)
- [ ] T053 [US3] Verify User Story 3 acceptance scenarios (all 4 Given-When-Then scenarios pass)

**Checkpoint**: At this point, User Story 3 (Update Task) should be fully functional and testable independently

---

## Phase 6: User Story 4 - Delete a Task (Priority: P2)

**Goal**: Users can remove tasks by ID with confirmation prompt before deletion. Invalid IDs rejected gracefully.

**Independent Test**: Create task → Select Delete Task → Enter ID and confirm → Verify task removed → Test confirmation rejection → Test invalid ID handling

### Implementation for User Story 4

- [ ] T054 [P] [US4] Implement TaskManager.delete_task() method in src/services/task_manager.py with error handling
- [ ] T055 [P] [US4] Implement Menu.delete_task_flow() user prompts in src/cli/menu.py (ID and confirmation)
- [ ] T056 [US4] Implement Menu.delete_task_flow() confirmation validation (yes/no parsing)
- [ ] T057 [US4] Implement Menu.delete_task_flow() integration with TaskManager.delete_task()
- [ ] T058 [US4] Implement Menu.delete_task_flow() success and error message display via Formatter
- [ ] T059 [US4] Implement Menu.delete_task_flow() confirmation cancellation (no response preserves task)
- [ ] T060 [US4] Test TaskManager.delete_task() success case (unit test in tests/unit/test_task_manager.py)
- [ ] T061 [US4] Test TaskManager.delete_task() error case for non-existent ID (unit test in tests/unit/test_task_manager.py)
- [ ] T062 [US4] Test TaskManager.delete_task() removes task from collection (unit test in tests/unit/test_task_manager.py)
- [ ] T063 [US4] Test Menu.delete_task_flow() with confirmation (integration test in tests/integration/test_end_to_end.py)
- [ ] T064 [US4] Test Menu.delete_task_flow() with cancellation (integration test in tests/integration/test_end_to_end.py)
- [ ] T065 [US4] Verify User Story 4 acceptance scenarios (all 4 Given-When-Then scenarios pass)

**Checkpoint**: At this point, User Story 4 (Delete Task) should be fully functional and testable independently

---

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P1)

**Goal**: Users can toggle task status between Complete and Incomplete. Status change confirmed to user. Invalid IDs rejected gracefully.

**Independent Test**: Create task (Incomplete) → Select Mark Complete → Verify status changed → Toggle back to Incomplete → Verify status changed → Test invalid ID handling

### Implementation for User Story 5

- [ ] T066 [P] [US5] Implement TaskManager.toggle_task_status() method in src/services/task_manager.py with error handling
- [ ] T067 [P] [US5] Implement Menu.toggle_status_flow() user prompts in src/cli/menu.py (ID input)
- [ ] T068 [US5] Implement Menu.toggle_status_flow() determination of current status (display "Mark Complete" or "Mark Incomplete")
- [ ] T069 [US5] Implement Menu.toggle_status_flow() integration with TaskManager.toggle_task_status()
- [ ] T070 [US5] Implement Menu.toggle_status_flow() confirmation message display via Formatter
- [ ] T071 [US5] Test TaskManager.toggle_task_status() from Incomplete to Complete (unit test in tests/unit/test_task_manager.py)
- [ ] T072 [US5] Test TaskManager.toggle_task_status() from Complete to Incomplete (unit test in tests/unit/test_task_manager.py)
- [ ] T073 [US5] Test TaskManager.toggle_task_status() error case for non-existent ID (unit test in tests/unit/test_task_manager.py)
- [ ] T074 [US5] Test Menu.toggle_status_flow() status toggle (integration test in tests/integration/test_end_to_end.py)
- [ ] T075 [US5] Test Menu.toggle_status_flow() multiple toggles (integration test in tests/integration/test_end_to_end.py)
- [ ] T076 [US5] Verify User Story 5 acceptance scenarios (all 4 Given-When-Then scenarios pass)

**Checkpoint**: At this point, User Story 5 (Toggle Status) should be fully functional and testable independently

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final integration, edge case handling, and quality assurance

**Deliverable**: Production-ready CLI application with all user stories integrated

- [ ] T077 Implement main menu loop exit option in src/cli/menu.py
- [ ] T078 Implement main menu loop error recovery (invalid option returns to menu)
- [ ] T079 Test complete application workflow (add → view → update → delete → toggle) in tests/integration/test_end_to_end.py
- [ ] T080 Test edge cases (empty task list, rapid operations, invalid inputs) in tests/integration/test_end_to_end.py
- [ ] T081 Test error handling for all error scenarios in tests/contract/test_error_contracts.py
- [ ] T082 Verify all colored output displays correctly (success green, error red, warning yellow, info blue)
- [ ] T083 Run full test suite and verify all tests pass
- [ ] T084 Verify constitution compliance (layered architecture, no business logic in CLI, graceful error handling)
- [ ] T085 Final acceptance testing for all user story acceptance scenarios
- [ ] T086 Code quality review (meaningful names, no duplication, no commented code)

---

## Task Dependencies and Execution Order

### Execution Phases

```
Phase 1 (Setup): T001-T006
    ↓
Phase 2 (Foundation): T007-T016 ← Required before any user story
    ↓
Phase 3 (US1 - Add): T017-T027 ← Independent, MVP
    ↓
Phase 4 (US2 - View): T028-T038 ← Can start after Phase 3 checkpoint
    ↓
Phase 5 (US3 - Update): T039-T053 ← Can start after Phase 4 checkpoint
    ↓
Phase 6 (US4 - Delete): T054-T065 ← Can start after Phase 5 checkpoint
    ↓
Phase 7 (US5 - Toggle): T066-T076 ← Can start after Phase 6 checkpoint
    ↓
Phase 8 (Polish): T077-T086 ← After all user stories complete
```

### Parallelization Opportunities

**Within Phase 2 (Foundation)**:
- T007-T008: Task model (parallel)
- T011-T014: Formatter (parallel)

**Within Phase 3 (US1)**:
- T018-T019: Menu prompts (can start in parallel)

**Within Phase 4 (US2)**:
- T028: TaskManager.get_all_tasks() (no dependency)

**Within Phase 5 (US3)**:
- T039-T040: TaskManager methods (parallel)
- T041: Menu flow (can start after T039)

**Within Phase 6 (US4)**:
- T054-T055: TaskManager and Menu (parallel starts)

**Within Phase 7 (US5)**:
- T066-T067: TaskManager and Menu (parallel starts)

### Critical Dependencies

- **All Phase 2 tasks must complete before Phase 3 starts** (blocking gate)
- **Each user story's implementation tasks depend on Phase 2 completion**
- **Integration tests can only run after implementation for that story completes**

---

## Task Metrics

**Total Tasks**: 86

**Tasks by Phase**:
- Phase 1 (Setup): 6 tasks
- Phase 2 (Foundation): 10 tasks
- Phase 3 (US1): 11 tasks
- Phase 4 (US2): 11 tasks
- Phase 5 (US3): 15 tasks
- Phase 6 (US4): 12 tasks
- Phase 7 (US5): 11 tasks
- Phase 8 (Polish): 10 tasks

**Tasks by Type**:
- Implementation: 44 tasks
- Unit Testing: 32 tasks
- Integration Testing: 10 tasks

**MVP Scope (Phase 1-3)**: 27 tasks - Delivers Add Task functionality end-to-end

---

## Implementation Checklist

Use this checklist to track progress:

- [ ] All Phase 1 (Setup) tasks complete
- [ ] All Phase 2 (Foundation) tasks complete → Ready for user story work
- [ ] All Phase 3 (US1 - Add Task) tasks complete → MVP ready
- [ ] All Phase 4 (US2 - View Tasks) tasks complete → Can view all tasks
- [ ] All Phase 5 (US3 - Update Task) tasks complete → Can edit tasks
- [ ] All Phase 6 (US4 - Delete Task) tasks complete → Can remove tasks
- [ ] All Phase 7 (US5 - Toggle Status) tasks complete → Can track progress
- [ ] All Phase 8 (Polish) tasks complete → Production ready
- [ ] All tests pass (unit + integration + contract)
- [ ] Constitution compliance verified
- [ ] Ready for commit and merge
