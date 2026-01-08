# CLI Interface Contracts: Todo Application

## Command Syntax

### Add Command
```
python todo.py add "description text"
```

**Input**:
- Command: `add`
- Argument: Description text (string, up to 1000 characters)

**Output**:
- Success: "Added todo #X: description text\n" (to stdout)
- Error: Error message to stderr with exit code 1

**State Change**: Creates new TodoItem with next available ID, Completed=False, current timestamp

### List Command
```
python todo.py list
```

**Input**:
- Command: `list`
- Arguments: None

**Output**:
- Success: Formatted list of all TodoItems with ID, description, and completion status (to stdout)
- Empty list: "No todos found.\n" (to stdout)

**State Change**: None

### Update Command
```
python todo.py update ID "new description text"
```

**Input**:
- Command: `update`
- Argument 1: ID (positive integer)
- Argument 2: New description text (string, up to 1000 characters)

**Output**:
- Success: "Updated todo #ID: new description text\n" (to stdout)
- Error: Error message to stderr with exit code 1

**State Change**: Updates description of TodoItem with specified ID

### Complete Command
```
python todo.py complete ID
```

**Input**:
- Command: `complete`
- Argument 1: ID (positive integer)

**Output**:
- Success: "Completed todo #ID: description text\n" (to stdout)
- Error: Error message to stderr with exit code 1

**State Change**: Sets Completed=True for TodoItem with specified ID

### Delete Command
```
python todo.py delete ID
```

**Input**:
- Command: `delete`
- Argument 1: ID (positive integer)

**Output**:
- Success: "Deleted todo #ID: description text\n" (to stdout)
- Error: Error message to stderr with exit code 1

**State Change**: Removes TodoItem with specified ID from collection

### Help Command
```
python todo.py --help
python todo.py -h
```

**Input**:
- Option: `--help` or `-h`

**Output**:
- Help text with usage information (to stdout)

## Error Conditions

### Invalid Command
**Condition**: Unknown command provided
**Response**: Print help text and exit with code 1

### Missing Arguments
**Condition**: Required arguments not provided
**Response**: Print error message and help text, exit with code 1

### Invalid ID
**Condition**: Non-numeric or negative ID provided
**Response**: Print "Invalid ID format" to stderr, exit with code 1

### Non-existent ID
**Condition**: Valid ID format but no matching TodoItem
**Response**: Print "Todo with ID X not found" to stderr, exit with code 1

### Empty Description
**Condition**: Empty or whitespace-only description
**Response**: Print "Description cannot be empty" to stderr, exit with code 1

### Description Too Long
**Condition**: Description over 1000 characters
**Response**: Print "Description too long (max 1000 characters)" to stderr, exit with code 1

## Expected Exit Codes

- 0: Success
- 1: Error or invalid input
- 2: Command line usage error