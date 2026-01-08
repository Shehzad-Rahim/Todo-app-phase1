---
id: 001
title: Interactive Todo App Specification
stage: spec
date: 2026-01-07
surface: agent
model: Claude Sonnet 4.5
feature: interactive-todo-app
branch: 002-interactive-todo-app
user: user
command: sp.specify
labels: ["specification", "todo-app", "interactive", "cli", "python"]
links:
  spec: specs/002-interactive-todo-app/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/002-interactive-todo-app/spec.md
 - specs/002-interactive-todo-app/checklists/requirements.md
tests:
 - none
---

## Prompt

Phase I – Interactive In-Memory Python CLI Todo Application (Revised)

Status:
This specification supersedes all prior Phase-I `/sp.specify` documents.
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
  `python -m src` (or an explicitly defined equivalent)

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
- User can manage tasks end-to-end without restarting the program

## Response snapshot

Created comprehensive specification for the Interactive Menu-Driven Todo Application. The specification includes:

- Three prioritized user stories covering the interactive experience:
  - Interactive Task Management (P1 - Core experience)
  - Add and View Tasks (P1 - Foundational operations)
  - Update, Complete, and Delete Tasks (P2 - Management operations)

- Twenty-four functional requirements covering all aspects of the interactive menu system
- Key entity definition for Task with id, title, and completed attributes
- Ten measurable success criteria with specific behavioral and performance expectations
- Six edge cases covering error conditions and boundary scenarios

The spec clearly differentiates from the previous command-line version by specifying a single long-lived process with persistent in-memory state throughout the session. All requirements align with the interactive menu-driven approach and maintain state persistence as required.

## Outcome

- ✅ Impact: Complete specification for interactive todo app ready for planning
- 🧪 Tests: none
- 📁 Files: 2 files created (spec.md, requirements checklist)
- 🔁 Next prompts: Implementation planning phase
- 🧠 Reflection: Specification fully covers requirements and is ready for agent implementation

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin implementation planning