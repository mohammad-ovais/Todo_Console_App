"""
TodoService handles all business logic for todo operations using in-memory storage.
"""

from typing import Dict, List, Optional
from src.models.todo import Todo


class TodoService:
    """
    Service class to handle all todo-related operations.

    Uses in-memory dictionary storage with auto-incrementing ID generation.
    """

    def __init__(self):
        """Initialize the service with an empty todo store and ID counter."""
        self._todos: Dict[int, Todo] = {}
        self._next_id: int = 1

    def _generate_id(self) -> int:
        """Generate a new unique ID for a todo."""
        new_id = self._next_id
        self._next_id += 1
        return new_id

    def add_todo(self, description: str) -> Todo:
        """
        Add a new todo with the given description.

        Args:
            description: The text description of the new todo

        Returns:
            The created Todo object with a unique ID
        """
        if not isinstance(description, str) or not description.strip():
            raise ValueError("Description must be a non-empty string")

        new_id = self._generate_id()
        todo = Todo(id=new_id, description=description.strip())
        self._todos[new_id] = todo
        return todo

    def get_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """
        Retrieve a todo by its ID.

        Args:
            todo_id: The ID of the todo to retrieve

        Returns:
            The Todo object if found, None otherwise
        """
        if not isinstance(todo_id, int) or todo_id <= 0:
            raise ValueError(f"Todo ID must be a positive integer, got {todo_id}")

        return self._todos.get(todo_id)

    def get_all_todos(self) -> List[Todo]:
        """
        Retrieve all todos in the system.

        Returns:
            A list of all Todo objects, sorted by ID
        """
        return sorted(list(self._todos.values()), key=lambda t: t.id)

    def update_todo(self, todo_id: int, new_description: str) -> Optional[Todo]:
        """
        Update the description of an existing todo.

        Args:
            todo_id: The ID of the todo to update
            new_description: The new description for the todo

        Returns:
            The updated Todo object if successful, None if todo doesn't exist
        """
        if not isinstance(todo_id, int) or todo_id <= 0:
            raise ValueError(f"Todo ID must be a positive integer, got {todo_id}")

        if not isinstance(new_description, str) or not new_description.strip():
            raise ValueError("New description must be a non-empty string")

        todo = self._todos.get(todo_id)
        if todo:
            todo.update_description(new_description.strip())
            return todo
        return None

    def delete_todo(self, todo_id: int) -> bool:
        """
        Delete a todo by its ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            True if the todo was deleted, False if it didn't exist
        """
        if not isinstance(todo_id, int) or todo_id <= 0:
            raise ValueError(f"Todo ID must be a positive integer, got {todo_id}")

        if todo_id in self._todos:
            del self._todos[todo_id]
            return True
        return False

    def mark_todo_complete(self, todo_id: int) -> Optional[Todo]:
        """
        Mark a todo as complete.

        Args:
            todo_id: The ID of the todo to mark complete

        Returns:
            The updated Todo object if successful, None if todo doesn't exist
        """
        if not isinstance(todo_id, int) or todo_id <= 0:
            raise ValueError(f"Todo ID must be a positive integer, got {todo_id}")

        todo = self._todos.get(todo_id)
        if todo:
            todo.mark_complete()
            return todo
        return None

    def mark_todo_incomplete(self, todo_id: int) -> Optional[Todo]:
        """
        Mark a todo as incomplete.

        Args:
            todo_id: The ID of the todo to mark incomplete

        Returns:
            The updated Todo object if successful, None if todo doesn't exist
        """
        if not isinstance(todo_id, int) or todo_id <= 0:
            raise ValueError(f"Todo ID must be a positive integer, got {todo_id}")

        todo = self._todos.get(todo_id)
        if todo:
            todo.mark_incomplete()
            return todo
        return None

    def get_next_available_id(self) -> int:
        """
        Get the next available ID without consuming it.

        Returns:
            The next ID that will be assigned
        """
        return self._next_id

    def get_todos_count(self) -> int:
        """
        Get the total number of todos in the system.

        Returns:
            The count of todos
        """
        return len(self._todos)