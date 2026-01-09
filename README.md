# Todo Console Application

A command-line Todo application with in-memory storage, built with Python 3.13+.

## Overview

This is a simple console-based todo application that allows users to manage their tasks through a menu-driven interface. All todos are stored in memory during the application session.

## Features

- Add new todos with descriptions
- View all existing todos with completion status
- Update existing todo descriptions
- Delete specific todos
- Mark todos as complete/incomplete
- Clean exit functionality

## Requirements

- Python 3.13+
- uv package manager

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies:
   ```bash
   uv sync
   ```

## Usage

Run the application:
```bash
python3 -c "import sys; sys.path.append('.'); from src.cli.main import main; main()"
```

Or using uv (if configured):
```bash
uv run -m src.cli.main
```

Alternatively, you can run the test script to verify functionality:
```bash
python3 test_todo_functionality.py
```

## Menu Options

1. Add a new todo
2. View all todos
3. Update a todo
4. Delete a todo
5. Mark a todo as complete/incomplete
6. Exit the application

## Architecture

The application follows a simple CLI → Service → In-memory store architecture:
- `src/cli/main.py`: Menu-driven user interface
- `src/services/todo_service.py`: Business logic for todo operations
- `src/models/todo.py`: Data model for todo items