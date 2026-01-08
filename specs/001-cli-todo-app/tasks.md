---
description: "Task list for CLI Todo Application implementation"
---

# Tasks: CLI Todo Application

**Input**: Design documents from `/specs/001-cli-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan with src/, tests/ directories
- [x] T002 [P] Initialize Python project with pyproject.toml using UV
- [x] T003 [P] Configure pytest for testing framework as specified in plan

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create TodoItem data model in src/models/todo_item.py using dataclass as specified in research
- [x] T005 Create TodoList collection in src/models/todo_list.py with items list and next_id counter
- [x] T006 [P] Create TodoService in src/services/todo_service.py with add, list, update, complete, delete methods
- [x] T007 Create CLI argument parser in src/cli/todo_cli.py using argparse as specified in research
- [x] T008 Setup error handling infrastructure with proper exit codes and stderr messages
- [x] T009 [P] Create main application entry point in src/__main__.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add Todo Item (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items with descriptions and unique IDs

**Independent Test**: Can be fully tested by running the add command with a description and verifying the item appears in the list with a unique ID.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

- [ ] T010 [P] [US1] Unit test for TodoItem model in tests/unit/test_todo_item.py
- [ ] T011 [P] [US1] Integration test for add functionality in tests/integration/test_todo_service.py

### Implementation for User Story 1

- [x] T012 [US1] Implement TodoItem data model with ID, Description, Completed, CreatedAt attributes in src/models/todo_item.py
- [x] T013 [US1] Implement TodoList collection with add method in src/models/todo_list.py
- [x] T014 [US1] Implement add method in TodoService in src/services/todo_service.py
- [x] T015 [US1] Implement add command parsing in CLI interface in src/cli/todo_cli.py
- [x] T016 [US1] Add validation for description length (max 1000 chars) in src/services/todo_service.py
- [x] T017 [US1] Implement add command execution in main entry point in src/__main__.py
- [x] T018 [US1] Add proper success message "Added todo #X: description text\n" to stdout

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - View All Todo Items (Priority: P1)

**Goal**: Enable users to see all their todo items with their status and unique identifiers

**Independent Test**: Can be fully tested by adding items and then listing them to verify they appear correctly formatted.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T019 [P] [US2] Unit test for list functionality in tests/unit/test_todo_list.py
- [ ] T020 [P] [US2] Integration test for list functionality in tests/integration/test_todo_service.py

### Implementation for User Story 2

- [x] T021 [US2] Implement list method in TodoList collection in src/models/todo_list.py
- [x] T022 [US2] Implement list method in TodoService in src/services/todo_service.py
- [x] T023 [US2] Implement list command parsing in CLI interface in src/cli/todo_cli.py
- [x] T024 [US2] Implement list command execution in main entry point in src/__main__.py
- [x] T025 [US2] Format output as "ID | Status | Description" table as specified in contracts
- [x] T026 [US2] Handle empty list case with "No todos found.\n" message

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Update and Complete Todo Items (Priority: P2)

**Goal**: Enable users to modify existing todo items by updating their description or marking them as completed

**Independent Test**: Can be fully tested by adding an item, then updating its description or completion status, and verifying the changes persist.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T027 [P] [US3] Unit test for update/complete/delete functionality in tests/unit/test_todo_service.py
- [ ] T028 [P] [US3] Integration test for update/complete/delete functionality in tests/integration/test_todo_service.py

### Implementation for User Story 3

- [x] T029 [US3] Implement update method in TodoList collection in src/models/todo_list.py
- [x] T030 [US3] Implement complete method in TodoList collection in src/models/todo_list.py
- [x] T031 [US3] Implement delete method in TodoList collection in src/models/todo_list.py
- [x] T032 [US3] Implement update method in TodoService in src/services/todo_service.py
- [x] T033 [US3] Implement complete method in TodoService in src/services/todo_service.py
- [x] T034 [US3] Implement delete method in TodoService in src/services/todo_service.py
- [x] T035 [US3] Implement update command parsing in CLI interface in src/cli/todo_cli.py
- [x] T036 [US3] Implement complete command parsing in CLI interface in src/cli/todo_cli.py
- [x] T037 [US3] Implement delete command parsing in CLI interface in src/cli/todo_cli.py
- [x] T038 [US3] Implement update command execution in main entry point in src/__main__.py
- [x] T039 [US3] Implement complete command execution in main entry point in src/__main__.py
- [x] T040 [US3] Implement delete command execution in main entry point in src/__main__.py
- [x] T041 [US3] Add proper success messages for update, complete, delete operations to stdout
- [x] T042 [US3] Add error handling for non-existent IDs as specified in contracts

**Checkpoint**: All user stories should now be independently functional

---
## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T043 [P] Add help command functionality to CLI as specified in contracts
- [x] T044 [P] Add error handling for invalid command syntax as specified in contracts
- [x] T045 [P] Add validation for ID format (positive integers) as specified in contracts
- [x] T046 [P] Add validation for empty descriptions as specified in contracts
- [x] T047 [P] Add proper exit codes (0, 1, 2) as specified in contracts
- [x] T048 [P] Add support for special characters in descriptions as specified in spec
- [x] T049 [P] Documentation updates in README.md
- [x] T050 [P] End-to-end tests for CLI commands in tests/e2e/test_cli_commands.py
- [x] T051 Run quickstart.md validation

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before CLI interface
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for TodoItem model in tests/unit/test_todo_item.py"
Task: "Integration test for add functionality in tests/integration/test_todo_service.py"

# Launch all models for User Story 1 together:
Task: "Implement TodoItem data model with ID, Description, Completed, CreatedAt attributes in src/models/todo_item.py"
Task: "Implement TodoList collection with add method in src/models/todo_list.py"
```

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence