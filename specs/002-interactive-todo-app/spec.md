# Feature Specification: Interactive Menu-Driven Todo Application

**Feature Branch**: `002-interactive-todo-app`
**Created**: 2026-01-07
**Status**: Draft
**Input**: User description: "Phase I – Interactive In-Memory Python CLI Todo Application (Revised)

Status:
This specification supersedes all prior Phase-I \`/sp.specify\` documents.
Any behavior not defined here is considered undefined and must not be implemented.

Target audience:
Agentic development systems and reviewers validating correct interactive CLI
behavior, in-memory state management, and deterministic execution.

Objective:
Define a fully interactive, menu-driven Python console todo application that
maintains task state in memory for the entire runtime and behaves identically
across terminals (VS Code, Windows, Ubuntu).

Fundamental execution model:
- The application MUST run as a single long-lived process
- A single main loop MUST control program flow
- The process MUST NOT terminate after executing one command
- All user actions MUST operate on the same in-memory task collection
- State MUST persist until the user explicitly exits

Startup behavior:
- On launch, the application MUST immediately display the following menu:

  1. Add Task
  2. View Tasks List
  3. Update Task
  4. Delete Task
  5. Mark Task as Complete
  6. Mark Task as Incomplete
  7. Exit

- The application MUST prompt the user to select a menu option
- After completing options 1–6, the menu MUST be shown again
- Selecting option 7 MUST terminate the program cleanly

Task domain model:
Each task MUST have:
- id: integer, unique, auto-incrementing, starting at 1
- title: non-empty string
- completed: boolean (default: False)

ID rules:
- IDs MUST be assigned in ascending order
- IDs MUST remain stable for the lifetime of the program
- IDs MUST NOT be reused during the same runtime
- All task operations MUST reference tasks by ID

In-memory state rules:
- The task list MUST be initialized exactly once at program start
- The same task list MUST be shared across all menu interactions
- No operation may re-initialize or discard existing state
- No file system, database, or external persistence is permitted

Functional requirements:

1. Add Task
   - Prompt user for task title
   - Reject empty input
   - Create a new task with the next available ID
   - Store task in memory
   - Display confirmation including assigned ID

2. View Tasks List
   - Display all tasks with:
     - ID
     - Title
     - Status (Complete / Incomplete)
   - If no tasks exist, display "No tasks found"

3. Update Task
   - Display all existing tasks
   - Prompt user to enter a task ID
   - If ID exists:
     - Prompt for new title
     - Reject empty input
     - Update the task title
     - Confirm successful update
   - If ID does not exist:
     - Display "Todo with id X not found"

4. Delete Task
   - Display all existing tasks
   - Prompt user to enter a task ID
   - If ID exists:
     - Remove the task from memory
     - Confirm deletion
   - If ID does not exist:
     - Display "Todo with id X not found"

5. Mark Task as Complete
   - Prompt user to enter a task ID
   - If ID exists:
     - Set completed = True
     - Confirm status change
   - If ID does not exist:
     - Display "Todo with id X not found"

6. Mark Task as Incomplete
   - Prompt user to enter a task ID
   - If ID exists:
     - Set completed = False
     - Confirm status change
   - If ID does not exist:
     - Display "Todo with id X not found"

Error handling requirements:
- Invalid menu selections MUST NOT crash the program
- Non-numeric input for menu or IDs MUST be handled gracefully
- Errors MUST display a clear message
- After any error, the application MUST return to the main menu

Technical constraints:
- Language: Python 3.13+
- Environment: Console / Terminal (VS Code, Windows, Ubuntu)
- Dependency management: UV
- Python standard library only
- Single-process, interactive runtime
- Entry point MUST be runnable via:
  \`python -m src\` (or an explicitly defined equivalent)

Not building:
- One-shot CLI commands
- File or database persistence
- Web APIs or UI
- Authentication or multi-user support
- AI, NLP, or chatbot features
- Concurrency or background processing

Success criteria:
- Application is fully interactive
- Tasks persist correctly during runtime
- Task IDs resolve correctly for all operations
- No task state is lost between actions
- Behavior is consistent across environments
- User can manage tasks end-to-end without restarting the program"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Interactive Task Management (Priority: P1)

A user wants to manage their todo tasks through an interactive menu-driven interface that maintains state during the entire session. The user should be able to perform multiple operations without restarting the application.

**Why this priority**: This is the core interactive experience that differentiates this application from the previous command-line version. It provides a continuous workflow for task management.

**Independent Test**: Can be fully tested by launching the application and performing multiple operations (add, view, update, delete) without exiting.

**Acceptance Scenarios**:

1. **Given** the application is launched, **When** user sees the main menu, **Then** user can select options 1-7 and the application responds appropriately without terminating
2. **Given** the application is running with tasks in memory, **When** user performs multiple operations (add, update, delete), **Then** all changes persist in the same session and are reflected in subsequent operations

---

### User Story 2 - Add and View Tasks (Priority: P1)

A user wants to add new tasks and view the current list of tasks with their status. The application should maintain these tasks in memory for the duration of the session.

**Why this priority**: These are the foundational operations that users need to create and observe their task list.

**Independent Test**: Can be fully tested by adding tasks and viewing them to verify they appear correctly with proper IDs and status.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** user selects "Add Task" and enters a title, **Then** a new task is created with the next available ID and confirmation is shown
2. **Given** the application has tasks, **When** user selects "View Tasks List", **Then** all tasks are displayed with ID, title, and status (Complete/Incomplete)

---

### User Story 3 - Update, Complete, and Delete Tasks (Priority: P2)

A user wants to modify existing tasks by updating titles, changing completion status, or removing tasks from the list. The application should handle these operations correctly with proper error handling.

**Why this priority**: These operations allow users to maintain and manage their task list effectively.

**Independent Test**: Can be fully tested by adding tasks, then modifying them through update, complete, and delete operations.

**Acceptance Scenarios**:

1. **Given** the application has tasks, **When** user selects "Update Task" and enters a valid ID with new title, **Then** the task title is updated and confirmation is shown
2. **Given** the application has an incomplete task, **When** user selects "Mark Task as Complete" and enters the ID, **Then** the task status changes to Complete with confirmation
3. **Given** the application has a completed task, **When** user selects "Mark Task as Incomplete" and enters the ID, **Then** the task status changes to Incomplete with confirmation
4. **Given** the application has a task, **When** user selects "Delete Task" and enters the ID, **Then** the task is removed and confirmation is shown

---

### Edge Cases

- What happens when user enters invalid menu selection? The application should display error and return to main menu.
- What happens when user enters non-numeric input for IDs? The application should handle gracefully with error message.
- What happens when user enters ID that doesn't exist? The application should display "Todo with id X not found".
- What happens when user enters empty title for add/update? The application should reject empty input.
- What happens when user tries to view tasks when list is empty? The application should display "No tasks found".

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST run as a single long-lived process with a main loop controlling program flow
- **FR-002**: System MUST NOT terminate after executing one command; process continues until user exits
- **FR-003**: System MUST display main menu on startup with options 1-7 as specified
- **FR-004**: System MUST prompt user for menu selection and respond appropriately to options 1-6
- **FR-005**: System MUST return to main menu after completing options 1-6
- **FR-006**: System MUST terminate cleanly when user selects option 7 (Exit)
- **FR-007**: System MUST maintain all tasks in memory for the entire runtime of the application
- **FR-008**: System MUST assign task IDs in ascending order starting from 1
- **FR-009**: System MUST ensure IDs remain stable and are not reused during the same runtime
- **FR-010**: System MUST implement "Add Task" functionality that prompts for title and creates new task
- **FR-011**: System MUST reject empty input for task titles in Add Task operation
- **FR-012**: System MUST implement "View Tasks List" functionality that displays all tasks with ID, title, and status
- **FR-013**: System MUST display "No tasks found" when task list is empty in View Tasks operation
- **FR-014**: System MUST implement "Update Task" functionality that shows existing tasks and allows title update
- **FR-015**: System MUST implement "Delete Task" functionality that removes specified task from memory
- **FR-016**: System MUST implement "Mark Task as Complete" functionality that sets completed status to True
- **FR-017**: System MUST implement "Mark Task as Incomplete" functionality that sets completed status to False
- **FR-018**: System MUST display "Todo with id X not found" when user enters non-existent task ID
- **FR-019**: System MUST handle invalid menu selections gracefully without crashing
- **FR-020**: System MUST handle non-numeric input for menu or IDs gracefully with error messages
- **FR-021**: System MUST return to main menu after any error occurs
- **FR-022**: System MUST be runnable via `python -m src` command
- **FR-023**: System MUST use only Python standard library (no external dependencies)
- **FR-024**: System MUST initialize task list exactly once at program start

### Key Entities

- **Task**: Represents a single task with the following attributes:
  - id: Integer, unique, auto-incrementing, starting at 1
  - title: String, non-empty, represents the task description
  - completed: Boolean, indicates completion status (default: False)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can launch the application and interact with the menu system without crashes during extended sessions
- **SC-002**: Tasks persist correctly in memory throughout the entire runtime and are accessible across all operations
- **SC-003**: Task IDs resolve correctly for all operations and follow ascending sequence without reuse during runtime
- **SC-004**: No task state is lost between operations within the same session
- **SC-005**: Application behaves consistently across different terminal environments (VS Code, Windows, Ubuntu)
- **SC-006**: Users can manage tasks end-to-end without needing to restart the program
- **SC-007**: Error handling works gracefully without program termination for invalid inputs
- **SC-008**: All 7 main menu options function correctly with proper user feedback
- **SC-009**: Task lifecycle operations (add, update, complete, delete) work as specified
- **SC-010**: Application starts successfully with `python -m src` command and displays initial menu
