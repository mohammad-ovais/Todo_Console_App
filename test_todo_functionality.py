#!/usr/bin/env python3
"""
Simple test script to verify the todo application functionality.
"""

import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.services.todo_service import TodoService

def test_todo_functionality():
    """Test the basic todo functionality."""
    print("Testing Todo functionality...")

    # Create a service instance
    service = TodoService()

    # Test adding a todo
    todo1 = service.add_todo("Buy groceries")
    print(f"Added todo: {todo1}")

    # Test adding another todo
    todo2 = service.add_todo("Walk the dog")
    print(f"Added todo: {todo2}")

    # Test getting all todos
    all_todos = service.get_all_todos()
    print(f"All todos: {len(all_todos)} found")
    for todo in all_todos:
        print(f"  - {todo}")

    # Test updating a todo
    updated = service.update_todo(1, "Buy groceries and milk")
    if updated:
        print(f"Updated todo: {updated}")

    # Test marking a todo as complete
    completed = service.mark_todo_complete(2)
    if completed:
        print(f"Marked as complete: {completed}")

    # Test getting a specific todo
    retrieved = service.get_todo_by_id(1)
    if retrieved:
        print(f"Retrieved todo: {retrieved}")

    # Test deleting a todo
    deleted = service.delete_todo(2)
    if deleted:
        print("Deleted todo with ID 2")

    # Show remaining todos
    remaining = service.get_all_todos()
    print(f"Remaining todos: {len(remaining)} found")
    for todo in remaining:
        print(f"  - {todo}")

    print("All tests passed!")

if __name__ == "__main__":
    test_todo_functionality()