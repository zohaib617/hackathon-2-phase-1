# CLI Todo Application Constitution

## Core Principles

### I. Spec-Driven Development (Mandatory)
Manual coding is strictly prohibited. All implementation must flow from specifications, plans, and task definitions. Every feature, bug fix, and refactoring begins with a written spec that is approved before any code is generated. This discipline ensures deterministic, auditable, and reproducible outputs.

### II. Layered Architecture
The application must maintain clear separation of concerns: (1) CLI layer (input/output handling), (2) service layer (business logic), (3) data layer (task model and in-memory storage). No business logic shall reside in the CLI layer; CLI only handles user interaction and formatting.

### III. User Experience Consistency
All CLI interactions must provide clear, consistent feedback. Success operations use info-level messages. Errors are prominent and actionable. Warnings highlight risks. Output formatting is human-readable by default, with optional JSON for machine processing. Status indicators (e.g., ✓ Complete, ○ Incomplete) are always visible and consistent.

### IV. In-Memory Data Model
All task data persists only in application memory during execution. No database, no file system, no persistence beyond runtime. Task state is lost on application exit. This constraint simplifies Phase-1 scope and establishes the foundation for future persistence mechanisms.

### V. Task Entity Integrity
Every task MUST have: (1) Unique auto-generated ID, (2) Mandatory title (non-empty), (3) Optional description, (4) Explicit status (Complete or Incomplete), (5) Timestamps for creation/modification. Task IDs are immutable and monotonically increasing. IDs are the only mechanism for task lookup and modification.

### VI. Graceful Error Handling
Invalid input, missing tasks, and malformed commands must be caught and reported with user-friendly messages. No raw exceptions or stack traces are exposed to the user. Every error path must explain what went wrong and suggest remediation.

### VII. Minimal Dependencies
The project uses only essential, production-grade Python libraries appropriate for CLI applications. No web frameworks, GUI libraries, or heavy third-party dependencies. Dependencies must be justified and documented.

### VIII. Clean Code Standards
Code must be readable, maintainable, and free of duplication. Meaningful names for functions, classes, and variables are non-negotiable. Complex logic is broken into small, testable functions. Comments explain the "why", not the "what". No commented-out code is committed.

## Development Workflow

All development follows the Spec-Kit Plus workflow:

1. **Specification Phase**: Feature requirements and acceptance criteria are written in `specs/<feature>/spec.md` and approved by stakeholders before implementation begins.

2. **Planning Phase**: Architectural decisions, interfaces, and implementation strategy are captured in `specs/<feature>/plan.md`.

3. **Task Generation**: Detailed, testable tasks are generated in `specs/<feature>/tasks.md`, each with clear acceptance criteria and validation steps.

4. **Implementation Phase**: Tasks are executed in order. Code is generated based on task definitions. Every task must include automated tests.

5. **Verification**: All tests pass. Code is reviewed for alignment with constitution principles. Changes are committed with clear, structured messages.

## Quality Gates

- **Specification Gate**: No planning begins without a complete, approved spec.
- **Planning Gate**: No implementation begins without a complete architecture plan and test strategy.
- **Test Gate**: Every task must include and pass automated tests. Test-first discipline is mandatory.
- **Code Review Gate**: All code must be reviewed for architecture alignment and principle compliance before merge.
- **Reproducibility Gate**: The workflow must be auditable and reproducible; all decisions are documented in specs and plans.

## Dependency Constraints

- **Python Version**: 3.13 or higher.
- **Package Manager**: UV for deterministic, reproducible builds.
- **CLI Libraries**: Minimal set (argument parsing, colored output, structured printing).
- **Testing Framework**: Pytest for unit and integration tests.
- **No External Services**: Application operates entirely offline with no external API calls.

## Acceptance Criteria Standards

All specifications and task definitions must include clear, testable acceptance criteria:

- Each criterion must be verifiable by automated test or manual inspection.
- Acceptance criteria must be specific and measurable (avoid vague language like "should" or "might").
- Edge cases and error conditions must be explicitly tested.
- Performance requirements (if any) must be stated with concrete thresholds.

## Governance

This Constitution is the authoritative governing document for all development activities. All specifications, plans, tasks, and code must align with these principles.

**Amendment Process**: Changes to this Constitution require explicit user approval. When amendments are proposed, they are documented with rationale and impact analysis before integration.

**Compliance Verification**: Every specification, plan, and task review includes a Constitution Alignment Check. All deviations must be justified and documented.

**Version Semantics**:
- **MAJOR**: Backward-incompatible principle removals or redefinitions.
- **MINOR**: New principles, sections, or materially expanded guidance.
- **PATCH**: Clarifications, wording refinements, non-semantic updates.

**Version**: 1.0.0 | **Ratified**: 2025-12-30 | **Last Amended**: 2025-12-30
