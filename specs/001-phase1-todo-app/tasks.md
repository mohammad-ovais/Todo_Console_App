---
description: "Task list for Phase I Todo In-Memory Python Console Application"
---

# Tasks: Phase I Todo In-Memory Python Console Application

**Input**: Design documents from `/specs/001-phase1-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: No automated tests required - manual validation via CLI interaction per feature specification.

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

- [X] T001 Create project directory structure (src/models/, src/services/, src/cli/)
- [X] T002 Create pyproject.toml with Python 3.13+ configuration
- [X] T003 [P] Create README.md with setup and usage instructions

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Todo data model in src/models/todo.py
- [X] T005 Create TodoService in src/services/todo_service.py with in-memory storage
- [X] T006 Set up in-memory store structure using dictionary as per data model
- [X] T007 Implement auto-incrementing ID generation mechanism

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and Manage Todos (Priority: P1) 🎯 MVP

**Goal**: Enable users to interact with a command-line Todo application to manage daily tasks with full CRUD operations (add, view, update, delete, mark complete)

**Independent Test**: Can be fully tested by running the application and performing all CRUD operations on todos, delivering complete task management functionality.

### Implementation for User Story 1

- [X] T008 [P] [US1] Create add_todo functionality in TodoService (per FR-002)
- [X] T009 [P] [US1] Create get_all_todos functionality in TodoService (per FR-003)
- [X] T010 [P] [US1] Create update_todo functionality in TodoService (per FR-004)
- [X] T011 [P] [US1] Create delete_todo functionality in TodoService (per FR-005)
- [X] T012 [P] [US1] Create mark_todo_complete functionality in TodoService (per FR-006)
- [X] T013 [US1] Implement in-memory storage maintenance (per FR-007)
- [X] T014 [US1] Add input validation and error handling (per FR-009)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Interactive CLI Experience (Priority: P2)

**Goal**: Provide a clear, intuitive menu-driven interface that makes navigating the todo application easy and efficient without requiring extensive training or documentation

**Independent Test**: Can be tested by verifying the menu system is intuitive and users can navigate between functions without confusion.

### Implementation for User Story 2

- [X] T015 [US2] Create main CLI application structure in src/cli/main.py
- [X] T016 [US2] Implement menu-driven interface with numbered options (per FR-008)
- [X] T017 [US2] Connect CLI menu options to TodoService methods
- [X] T018 [US2] Add user input validation and appropriate error messages (per FR-009)
- [X] T019 [US2] Handle invalid menu options with proper error messages

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Clean Application Exit (Priority: P3)

**Goal**: Allow users to exit the application cleanly without crashes or data loss (though data persistence is not required for this phase)

**Independent Test**: Can be tested by selecting the exit option and verifying the application terminates gracefully.

### Implementation for User Story 3

- [X] T020 [US3] Add clean exit functionality to CLI application (per FR-010)
- [X] T021 [US3] Implement graceful shutdown mechanism
- [X] T022 [US3] Add exit confirmation and termination messages

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T023 [P] Update README.md with complete usage instructions
- [X] T024 [P] Add input validation for all user inputs across all stories
- [X] T025 Handle edge cases (empty todo lists, invalid IDs, etc.) per spec
- [X] T026 [P] Add proper error handling for all operations
- [X] T027 [P] Add logging and user-friendly messages
- [X] T028 Run manual validation following quickstart.md to verify all features work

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 components
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Depends on US1 and US2 components

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- All models/services within User Story 1 marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members after foundational phase

---

## Parallel Example: User Story 1

```bash
# Launch all service methods for User Story 1 together:
Task: "Create add_todo functionality in TodoService (per FR-002)"
Task: "Create get_all_todos functionality in TodoService (per FR-003)"
Task: "Create update_todo functionality in TodoService (per FR-004)"
Task: "Create delete_todo functionality in TodoService (per FR-005)"
Task: "Create mark_todo_complete functionality in TodoService (per FR-006)"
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
   - Developer B: User Story 2 (after foundational)
   - Developer C: User Story 3 (after foundational)
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence