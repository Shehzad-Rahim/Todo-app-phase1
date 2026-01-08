# Quickstart Guide: CLI Todo Application

## Prerequisites

- Python 3.13+ installed
- UV package manager installed (for dependency management as specified in constitution)

## Setup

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

### Add a new todo:
```bash
python -m src "add" "Buy groceries"
```

### List all todos:
```bash
python -m src "list"
```

### Update a todo:
```bash
python -m src "update" 1 "Buy groceries and cook dinner"
```

### Mark a todo as completed:
```bash
python -m src "complete" 1
```

### Delete a todo:
```bash
python -m src "delete" 1
```

## Example Session

```
$ python -m src add "Learn Python"
Added todo #1: Learn Python

$ python -m src add "Build CLI app"
Added todo #2: Build CLI app

$ python -m src list
ID | Status    | Description
---|-----------|-------------
1  | Pending   | Learn Python
2  | Pending   | Build CLI app

$ python -m src complete 1
Completed todo #1: Learn Python

$ python -m src list
ID | Status    | Description
---|-----------|-------------
1  | Completed | Learn Python
2  | Pending   | Build CLI app

$ python -m src update 2 "Build CLI app with Python"
Updated todo #2: Build CLI app with Python

$ python -m src delete 1
Deleted todo #1: Learn Python

$ python -m src list
ID | Status    | Description
---|-----------|-------------
2  | Pending   | Build CLI app with Python
```

## Troubleshooting

- If you get "command not found" errors, make sure you're running from the repository root
- If you get import errors, activate your virtual environment: `source .venv/bin/activate`
- All commands must be run from the repository root directory

## Architecture Overview

- `src/models/todo_item.py`: Data model for TodoItem
- `src/services/todo_service.py`: Business logic for todo operations
- `src/cli/todo_cli.py`: Command-line interface
- `src/__main__.py`: Application entry point