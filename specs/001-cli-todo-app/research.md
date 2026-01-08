# Research: CLI Todo Application

## Decision: Python CLI Framework Choice
**Rationale**: Using Python's built-in `argparse` module for command-line parsing as it's part of the standard library and meets constitutional requirements for no external dependencies.
**Alternatives considered**:
- `click` library (rejected - external dependency not allowed)
- `sys.argv` direct parsing (considered but argparse is more robust)

## Decision: In-Memory Storage Approach
**Rationale**: Using a simple Python list to store TodoItem objects in memory, with a counter for ID assignment. This satisfies the requirement for no external persistence while maintaining data integrity during runtime.
**Alternatives considered**:
- Dictionary with ID keys (also considered viable)
- Global variables approach (rejected - less maintainable)

## Decision: Date/Time Handling
**Rationale**: Using Python's built-in `datetime` module from standard library to handle timestamps for todo creation time.
**Alternatives considered**:
- Unix timestamp integers (considered but datetime is more readable)
- Third-party libraries like `arrow` (rejected - external dependency not allowed)

## Decision: Error Handling Strategy
**Rationale**: Implementing clear error messages to stderr with appropriate exit codes, following standard CLI conventions. This ensures operational clarity as required by the constitution.
**Alternatives considered**:
- Exception-based flow (considered but user-friendly messages preferred)
- Logging to files (rejected - violates no-persistence requirement)

## Decision: Data Model Implementation
**Rationale**: Using a Python dataclass for TodoItem to provide clean, structured data representation with type hints for better code clarity and maintainability.
**Alternatives considered**:
- Simple dictionaries (considered but less structured)
- Named tuples (considered but immutable, harder to update status)