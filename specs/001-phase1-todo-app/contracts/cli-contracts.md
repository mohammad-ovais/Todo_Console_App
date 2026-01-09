# API Contracts for Phase I Todo In-Memory Python Console Application

## CLI Interface Contracts

### Add Todo
- **Action**: User selects "Add Todo" option from menu
- **Input**: Text description of the task
- **Output**: Confirmation message with assigned ID
- **Error Conditions**: Empty description input

### View Todos
- **Action**: User selects "View Todos" option from menu
- **Input**: None
- **Output**: List of all todos with ID, description, and completion status
- **Error Conditions**: No todos exist

### Update Todo
- **Action**: User selects "Update Todo" option from menu
- **Input**: Todo ID and new description
- **Output**: Confirmation message
- **Error Conditions**: Invalid ID, empty new description

### Delete Todo
- **Action**: User selects "Delete Todo" option from menu
- **Input**: Todo ID
- **Output**: Confirmation message
- **Error Conditions**: Invalid ID

### Mark Todo Complete/Incomplete
- **Action**: User selects "Mark Todo Complete/Incomplete" option from menu
- **Input**: Todo ID
- **Output**: Confirmation message
- **Error Conditions**: Invalid ID

### Exit Application
- **Action**: User selects "Exit" option from menu
- **Input**: None
- **Output**: Graceful shutdown message
- **Error Conditions**: None