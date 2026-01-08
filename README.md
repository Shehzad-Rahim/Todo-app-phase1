# CLI Todo Application

A simple, in-memory command-line todo application implemented in Python. This application allows users to manage their todo items through an **interactive menu-driven interface** with no external dependencies or persistence.

## Features

- Add new todo items
- List all todo items with status
- Update existing todo item descriptions
- Mark todo items as completed
- Delete todo items
- All data stored in memory only (no files or databases)

## Prerequisites

- Python 3.13+
- UV package manager (for dependency management)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Set up the Python environment:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

## Usage

Run the interactive application:

python3 -m src

You will see the following menu:

Welcome to the CLI Todo Application!

Choose an option:
1) Add
2) List
3) Update
4) Complete
5) Delete
6) Exit
Enter your choice (1-6):

Follow the prompts to manage your todos interactively.

Menu Options Explained

#1 Add – Enter a description to create a new todo item.
#2 List – View all tasks with their IDs and status.
#3 Update – Select a task by ID and provide a new description.
#4 Complete – Select a task by ID to mark as completed.
#5 Delete – Remove a task by ID from the in-memory list.
#6 Exit – Exit the application gracefully.

## Example Interactive Session

```
$ python3 -m src
Welcome to the CLI Todo Application!

Choose an option:
1) Add
2) List
3) Update
4) Complete
5) Delete
6) Exit
Enter your choice (1-6): 1
Enter description: Learn Python
Added todo #1: Learn Python

Enter your choice (1-6): 1
Enter description: Build CLI app
Added todo #2: Build CLI app

Enter your choice (1-6): 2
ID | Status    | Description
---|-----------|-------------
 1 | Pending   | Learn Python
 2 | Pending   | Build CLI app

Enter your choice (1-6): 4
Enter ID to complete: 1
Completed todo #1: Learn Python

Enter your choice (1-6): 2
ID | Status    | Description
---|-----------|-------------
 1 | Completed | Learn Python
 2 | Pending   | Build CLI app

Enter your choice (1-6): 3
Enter ID to update: 2
Enter new description: Build CLI app with Python
Updated todo #2: Build CLI app with Python

Enter your choice (1-6): 5
Enter ID to delete: 1
Deleted todo #1: Learn Python

Enter your choice (1-6): 2
ID | Status    | Description
---|-----------|-------------
 2 | Pending   | Build CLI app with Python

Enter your choice (1-6): 6
Goodbye!

```

## Architecture

TThe application follows a clean architecture with clear separation of concerns:

src/models/: Data models (TodoItem, TodoList)
src/services/: Business logic (TodoService)
src/cli/: Command-line interface (TodoCLI)
src/__main__.py: Application entry point

## Error Handling

- Invalid menu choices display an error message and re-prompt.
- Invalid task IDs display error messages.
- Empty or too-long descriptions display error messages (max 1000 chars).
- Keyboard interrupts (Ctrl+C) or EOF exit gracefully.

## Exit Codes

- 0: Success
- 1: Error or invalid input
- 2: Command line usage error

## Development

To run tests:
```bash
pytest
```

To run the application in development mode:
```bash
python3 -m src [command] [arguments]
```

## Constraints

- All data is stored in memory only (no persistence)
- Maximum 1000 characters per todo description
- No external dependencies beyond Python standard library
- Single-user application
- Interactive menu-driven CLI session for managing to