# Contract: Error Handling and User Messages

**Purpose**: Define error responses and user-friendly messaging standards

**Version**: 1.0 | **Date**: 2025-12-30

## Error Handling Philosophy

All errors are handled gracefully with user-friendly messages. No raw exceptions or stack traces are exposed to the user. The system recovers from all error conditions and returns control to the user with clear guidance on remediation.

## Service Layer Error Responses

Services return structured errors instead of raising exceptions:

```python
{
  "error": "ErrorType",
  "message": "User-friendly message"
}
```

**Advantages**:
- No exception handling needed in CLI layer
- Predictable error structure
- Easy to test
- Prevents exception leakage to user

## Standard Error Types and Messages

### TaskNotFound

**When**: Task ID doesn't exist in collection

**Error Response**:
```python
{
  "error": "TaskNotFound",
  "message": "Task not found (ID: 123). Please check the ID and try again."
}
```

**User-Visible Display**:
```
❌ ERROR: Task not found (ID: 123). Please check the ID and try again.
```

**Applicable Operations**: `get_task_by_id`, `update_task`, `delete_task`, `toggle_task_status`

**Recovery**: User prompted to re-enter valid ID or view task list for available IDs

### EmptyTitleError

**When**: User attempts to add or update task with empty or whitespace-only title

**Error Response**:
```python
{
  "error": "EmptyTitleError",
  "message": "Task title cannot be empty. Please enter a title."
}
```

**User-Visible Display**:
```
❌ ERROR: Task title cannot be empty. Please enter a title.
```

**Applicable Operations**: `add_task`, `update_task` (if title field provided)

**Recovery**: User re-prompted to enter title (no retry loop limit; user must provide valid title)

### InvalidInputError

**When**: User input doesn't match expected format or type

**Error Response**:
```python
{
  "error": "InvalidInputError",
  "message": "Invalid input: must be a whole number. Please try again."
}
```

**User-Visible Display** (examples):
```
❌ ERROR: Invalid input: must be a whole number. Please try again.
❌ ERROR: Invalid menu selection. Please enter a number between 1 and 5.
❌ ERROR: Please enter 'yes' or 'no' to confirm.
```

**Applicable Operations**: Menu input validation, ID parsing, confirmation parsing

**Recovery**: User re-prompted with clarification of expected format

### ValidationError (Generic)

**When**: Other validation failures occur

**Error Response**:
```python
{
  "error": "ValidationError",
  "message": "Invalid input: {specific details}"
}
```

**User-Visible Display** (example):
```
❌ ERROR: Invalid input: status must be 'Complete' or 'Incomplete'.
```

**Recovery**: User prompted to correct input

## CLI Layer Error Handling

### Input Validation Errors (Menu Level)

**Menu Selection Invalid**:
- User enters non-numeric or out-of-range number
- Error message: "Invalid menu selection. Please enter a number between 1 and 5."
- Recovery: Menu re-displayed with prompt to try again

**Task ID Invalid**:
- User enters non-numeric value for task ID
- Error message: "Invalid input: task ID must be a whole number. Please try again."
- Recovery: User re-prompted for task ID

**Confirmation Invalid**:
- User enters something other than "yes" or "no" for confirmation
- Error message: "Please enter 'yes' or 'no' to confirm deletion."
- Recovery: User re-prompted with confirmation question

### Service Error Response Handling

When service returns an error object, CLI:

1. Extracts error message from response
2. Formats with `formatter.display_error(message)`
3. Returns to main menu (or re-prompts for that specific input)
4. No exception handling needed (errors are expected values)

Example Flow:
```python
result = task_manager.delete_task(999)
if isinstance(result, dict) and "error" in result:
    formatter.display_error(result["message"])
    # Return to menu
else:
    formatter.display_success(f"Task deleted successfully.")
    # Return to menu
```

## Message Formatting and Display

### Success Messages

**Format**: Green colored text with confirmation

**Examples**:
```
✓ SUCCESS: Task created successfully. (ID: 1)
✓ SUCCESS: Task updated successfully.
✓ SUCCESS: Task marked as Complete.
✓ SUCCESS: Task marked as Incomplete.
✓ SUCCESS: Task deleted successfully.
```

**Implementation**: `formatter.display_success(message)`

### Error Messages

**Format**: Red colored text with problem and remediation

**Standard Structure**: "[Problem]. [Remediation]."

**Examples**:
```
❌ ERROR: Task not found (ID: 999). Please check the ID and try again.
❌ ERROR: Task title cannot be empty. Please enter a title.
❌ ERROR: Invalid menu selection. Please enter a number between 1 and 5.
```

**Implementation**: `formatter.display_error(message)`

### Warning Messages

**Format**: Yellow colored text for confirmation prompts

**Examples**:
```
⚠ WARNING: Are you sure you want to delete this task? (yes/no)
```

**Implementation**: `formatter.display_warning(message)`

### Info Messages

**Format**: Blue colored text for informational feedback

**Examples**:
```
ℹ INFO: Showing all tasks in your list.
ℹ INFO: Task list is empty. Add a task to get started!
```

**Implementation**: `formatter.display_info(message)`

## Error Scenarios and Handling

### Scenario 1: User Adds Task with Empty Title

```
Menu: "Enter task title: "
User: [presses Enter with no input]
     ↓
CLI validates empty input
     ↓
Menu calls TaskManager.add_task("", "description")
     ↓
TaskManager returns error: { "error": "EmptyTitleError", ... }
     ↓
Menu extracts message and calls formatter.display_error()
     ↓
User sees: "❌ ERROR: Task title cannot be empty. Please enter a title."
     ↓
Menu re-prompts: "Enter task title: "
     ↓
User enters valid title
```

### Scenario 2: User Updates Non-Existent Task

```
Menu: "Enter task ID: "
User: "999"
     ↓
CLI validates 999 is numeric
     ↓
Menu calls TaskManager.get_task_by_id(999)
     ↓
TaskManager returns error: { "error": "TaskNotFound", ... }
     ↓
Menu extracts message and calls formatter.display_error()
     ↓
User sees: "❌ ERROR: Task not found (ID: 999). Please check the ID and try again."
     ↓
Menu returns to main menu prompt
```

### Scenario 3: User Selects Invalid Menu Option

```
Menu: "Select an option (1-5): "
User: "xyz"
     ↓
CLI validates input is numeric
     ↓
Validation fails
     ↓
Menu calls formatter.display_error()
     ↓
User sees: "❌ ERROR: Invalid menu selection. Please enter a number between 1 and 5."
     ↓
Menu re-displays menu prompt
     ↓
User enters valid option
```

## No Exception Exposure Guarantee

**Invariant**: No Python exception or stack trace ever visible to user

**Implementation**:
- All service methods return errors, not exceptions
- All CLI input validated before service calls
- All service calls wrapped in result check (not try-catch)
- Application-level catch-all only for critical failures

**Error Recovery**: User always given opportunity to correct input or return to menu

## Message Consistency Standards

All user-facing messages must:

1. **Be Clear**: Avoid jargon; explain in simple terms
2. **Be Specific**: State exactly what went wrong (not "invalid input" but "task ID must be a number")
3. **Be Actionable**: Suggest next step ("Please check the ID" or "Please try again")
4. **Use Correct Color**: Success (green), Error (red), Warning (yellow), Info (blue)
5. **Be Concise**: One or two sentences maximum
6. **Be Consistent**: Same problems always produce same message

## Testing Requirements

- [ ] Service returns error object (not exception) for invalid operations
- [ ] Error message is user-friendly (no technical terms)
- [ ] CLI displays error message in red color
- [ ] Error message includes remediation guidance
- [ ] User can recover from all error conditions
- [ ] Empty title rejected on add_task
- [ ] Invalid task ID handled gracefully
- [ ] Invalid menu selection handled gracefully
- [ ] Confirmation validation works correctly
- [ ] No exceptions leak to user
- [ ] Success messages display correctly in green
- [ ] Warning messages display correctly in yellow
- [ ] Info messages display correctly in blue
