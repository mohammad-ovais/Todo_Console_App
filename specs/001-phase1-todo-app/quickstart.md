# Quickstart Guide for Phase I Todo In-Memory Python Console Application

## Prerequisites
- Python 3.13+
- uv package manager

## Setup
1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `uv sync`
4. Run the application: `uv run src/cli/main.py`

## Running the Application
```bash
uv run src/cli/main.py
```

## Using the Application
1. The application will display a menu with numbered options
2. Enter the number corresponding to the action you want to perform:
   - 1: Add a new todo
   - 2: View all todos
   - 3: Update a todo
   - 4: Delete a todo
   - 5: Mark a todo as complete/incomplete
   - 6: Exit the application
3. Follow the prompts for each action
4. The application maintains all todos in memory during the session

## Key Features
- Add todos with text descriptions
- View all todos with completion status
- Update existing todo descriptions
- Delete specific todos by ID
- Mark todos as complete/incomplete
- Clean exit functionality