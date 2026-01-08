# Data Model: CLI Todo Application

## TodoItem Entity

### Attributes
- **ID** (int): Unique numeric identifier assigned at creation, positive integer sequence starting from 1
- **Description** (str): Text content describing the task to be completed, maximum 1000 characters
- **Completed** (bool): Boolean indicating whether the task has been completed, default False
- **CreatedAt** (datetime): Timestamp of when the item was created, in UTC timezone

### Validations
- Description must not be empty or None
- Description must be 1000 characters or less
- ID must be unique within the application session
- ID must be a positive integer

### State Transitions
- **Creation**: ID assigned, Description set, Completed=False, CreatedAt set to current time
- **Update**: Description can be modified, other attributes remain unchanged
- **Complete**: Completed status changes from False to True, other attributes unchanged
- **Delete**: TodoItem is removed from memory

### Invariants
- Each TodoItem has a unique ID within the application session
- Once deleted, the ID is not reused during the same session
- CreatedAt timestamp never changes after creation
- Completed status can be set to True but not reverted to False (per spec assumption)

## TodoList Collection

### Structure
- **items** (list[TodoItem]): Ordered collection of TodoItem objects
- **next_id** (int): Counter for assigning next available ID, starts at 1

### Operations
- **Add(item: TodoItem)**: Adds item to collection with unique ID
- **Get(id: int)**: Retrieves item by ID, returns None if not found
- **Update(id: int, description: str)**: Updates description of existing item
- **Complete(id: int)**: Sets completed status of existing item to True
- **Delete(id: int)**: Removes item from collection
- **List()**: Returns all items in collection

### Constraints
- Collection exists only in memory during application runtime
- No persistence outside of current session
- Thread safety not required for this single-user CLI application