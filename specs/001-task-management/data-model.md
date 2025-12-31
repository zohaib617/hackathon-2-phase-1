# Data Model: CLI Todo Application

**Document**: Phase 1 Design Output | **Date**: 2025-12-30

## Entity Definitions

### Task Entity

**Purpose**: Represents a single todo item in the application.

**Attributes**:

| Attribute | Type | Description | Constraints | Mutable |
|-----------|------|-------------|-------------|---------|
| `id` | Integer | Unique identifier for the task | Auto-generated, monotonically increasing, starts at 1 | No |
| `title` | String | Brief description of the task | Non-empty, required | Yes |
| `description` | String | Detailed information about the task | Optional (can be empty string or None) | Yes |
| `status` | Enum | Current completion state | One of: `Complete` or `Incomplete` | Yes |
| `created_at` | DateTime | Timestamp of task creation | Set at creation, never modified | No |
| `modified_at` | DateTime | Timestamp of last modification | Updated whenever task changes | Yes |

**Validation Rules**:

1. **Title Validation**:
   - Must not be empty string or whitespace-only
   - Error message: "Task title cannot be empty. Please enter a title."
   - Enforced at: Service layer (TaskManager) on add and update operations

2. **Description Validation**:
   - Optional; can be None or empty string
   - No length limits specified
   - Enforced at: CLI layer (user prompted but no validation required)

3. **Status Validation**:
   - Must be exactly one of: `Complete`, `Incomplete`
   - Default: `Incomplete` for new tasks
   - Cannot be any other value

4. **ID Validation**:
   - Must be positive integer >= 1
   - IDs never reused, always increasing
   - Errors if ID does not exist: "Task not found (ID: X). Please check the ID and try again."

**State Transitions**:

```
[Task Created]
       ↓
[Incomplete] ←→ [Complete]
       ↓
[Task Deleted]
```

- New tasks always start as `Incomplete`
- Status can toggle between `Incomplete` and `Complete` any number of times
- Deletion removes task from collection (permanent)

**Timestamp Behavior**:

- `created_at`: Set to current UTC time when Task is instantiated. Never changes.
- `modified_at`: Set to current UTC time when Task is instantiated. Updated whenever any mutable field changes (title, description, status).

### Task Collection

**Purpose**: In-memory storage of all Task entities created during the session.

**Storage Mechanism**:

- List-based (ordered by creation time)
- Maintains insertion order for task display consistency
- No persistence beyond application runtime

**Operations**:

| Operation | Input | Output | Side Effects |
|-----------|-------|--------|--------------|
| `add_task(title, description)` | String, String | Task | Generates new ID, creates Task, adds to collection |
| `get_all_tasks()` | None | List[Task] | None (read-only) |
| `get_task_by_id(task_id)` | Integer | Task or Error | None (read-only) |
| `update_task(task_id, title, description)` | Integer, String?, String? | Task or Error | Updates specified fields, updates modified_at |
| `delete_task(task_id)` | Integer | Task or Error | Removes task from collection |
| `toggle_task_status(task_id)` | Integer | Task or Error | Flips status, updates modified_at |
| `next_task_id()` | None | Integer | Internal use; returns next ID and increments counter |

**ID Generation**:

- Monotonically increasing counter starting at 1
- Every add_task() increments counter and assigns ID
- No ID reuse; IDs never decrease
- Guaranteed unique within session

**Error Handling**:

All operations validate inputs and return errors instead of raising exceptions:

- **TaskNotFound**: When get_task_by_id/update_task/delete_task/toggle_task_status receives non-existent ID
- **EmptyTitleError**: When add_task or update_task receives empty/whitespace-only title
- **InvalidInputError**: When any operation receives invalid parameter type

Error format: `{ "error": "error_type", "message": "user_friendly_message" }`

## Constraints & Invariants

### Invariants (Always True)

1. **ID Uniqueness**: No two tasks have the same ID within a session
2. **Monotonic IDs**: Each new task's ID is greater than the previous task's ID
3. **Non-Empty Title**: Every task has a non-empty, non-whitespace title (enforced at service level)
4. **Valid Status**: Every task has exactly one of two status values: `Complete` or `Incomplete`
5. **Immutable ID**: A task's ID never changes once assigned
6. **Timestamp Order**: For each task, `created_at` ≤ `modified_at` always

### Constraints

1. **In-Memory Only**: No persistence to disk or database (by design)
2. **Single Session**: Data lost when process exits (by design)
3. **No Concurrent Access**: Single-user application; no locking needed
4. **No Distributed State**: All state in single process; no synchronization required

## Data Flow Diagrams

### Task Creation Flow

```
User Input (title, description)
        ↓
Menu validates input
        ↓
TaskManager.add_task(title, description)
        ↓
TaskManager generates next ID
        ↓
TaskManager creates Task(id, title, description, status=Incomplete, created_at=now, modified_at=now)
        ↓
Task added to collection
        ↓
Task returned to Menu
        ↓
Menu displays success message with Task ID and details
```

### Task Update Flow

```
User Input (task_id, new_title?, new_description?)
        ↓
Menu validates task_id is numeric
        ↓
TaskManager.update_task(task_id, title=new_title, description=new_description)
        ↓
TaskManager looks up task by ID (error if not found)
        ↓
TaskManager updates non-None fields only (preserves unspecified fields)
        ↓
TaskManager updates modified_at to current time
        ↓
Updated Task returned to Menu
        ↓
Menu displays success message with updated details
```

### Task Status Toggle Flow

```
User Input (task_id)
        ↓
Menu validates task_id is numeric
        ↓
TaskManager.toggle_task_status(task_id)
        ↓
TaskManager looks up task by ID (error if not found)
        ↓
TaskManager flips status: Incomplete → Complete, or Complete → Incomplete
        ↓
TaskManager updates modified_at to current time
        ↓
Updated Task returned to Menu
        ↓
Menu displays confirmation message with new status
```

## Serialization (Future Use)

While Phase 1 does not include persistence, the following contracts define how Task would be serialized if needed in future phases:

### JSON Representation

```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "milk, eggs, bread",
  "status": "Incomplete",
  "created_at": "2025-12-30T14:23:45Z",
  "modified_at": "2025-12-30T14:23:45Z"
}
```

### CSV Representation

```csv
id,title,description,status,created_at,modified_at
1,"Buy groceries","milk, eggs, bread",Incomplete,2025-12-30T14:23:45Z,2025-12-30T14:23:45Z
```

## Testing Implications

### Unit Tests (Data Integrity)

- Task creation with valid inputs
- Task validation (empty title rejection)
- ID uniqueness verification
- Status transition validation
- Timestamp ordering verification
- Immutability of ID and created_at

### Integration Tests (Collection Behavior)

- Add multiple tasks and verify ID increment
- Retrieve all tasks in creation order
- Retrieve single task by ID
- Update task fields independently
- Delete task and verify removal
- Toggle status multiple times
- Error cases: invalid ID, empty title, etc.

### Contract Tests (Error Format)

- Verify error responses have correct structure
- Verify error messages are user-friendly
- Verify no exceptions leak from service layer
