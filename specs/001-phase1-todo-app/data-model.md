# Data Model for Phase I Todo In-Memory Python Console Application

## Todo Entity

**Name**: Todo
**Description**: Represents a task with a unique identifier, text description, and completion status

### Fields
- **id** (int): Unique identifier for the todo item (auto-generated)
- **description** (str): Text description of the task
- **completed** (bool): Status indicating whether the task is completed (default: False)

### Relationships
- None (standalone entity)

### Validation Rules
- Description must not be empty or None
- ID must be unique within the application session
- ID must be a positive integer

### State Transitions
- **Incomplete → Complete**: When user marks todo as complete
- **Complete → Incomplete**: When user marks todo as incomplete (if feature supported)

## In-Memory Store Structure

### Data Structure
- **Type**: Dictionary (dict)
- **Key**: Integer ID of the todo
- **Value**: Todo object instance

### Example Structure
```python
{
    1: Todo(id=1, description="Buy groceries", completed=False),
    2: Todo(id=2, description="Walk the dog", completed=True),
    3: Todo(id=3, description="Finish report", completed=False)
}
```

### Operations Supported
- Add: Insert new todo with auto-generated ID
- Retrieve: Get todo by ID
- Update: Modify existing todo
- Delete: Remove todo by ID
- List: Get all todos