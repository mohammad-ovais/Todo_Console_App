#!/usr/bin/env python3
"""
Main CLI application for the Todo Console Application.

Provides a menu-driven interface for users to interact with their todos.
"""

import sys
import os
from typing import Optional

# Add the project root to the Python path to allow absolute imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from src.services.todo_service import TodoService


class TodoApp:
    """Main application class for the Todo CLI application."""

    def __init__(self):
        """Initialize the application with a TodoService."""
        self.service = TodoService()

    def display_menu(self):
        """Display the main menu options to the user."""
        print("\n" + "="*50)
        print("TODO APPLICATION")
        print("="*50)
        print("1. Add a new todo")
        print("2. View all todos")
        print("3. Update a todo")
        print("4. Delete a todo")
        print("5. Mark a todo as complete/incomplete")
        print("6. Exit")
        print("-"*50)

    def get_user_choice(self) -> int:
        """
        Get and validate the user's menu choice.

        Returns:
            The selected menu option (1-6)
        """
        while True:
            try:
                choice = input("Enter your choice (1-6): ").strip()
                if not choice:
                    print("Error: Please enter a number between 1 and 6.")
                    continue

                choice_num = int(choice)
                if 1 <= choice_num <= 6:
                    return choice_num
                else:
                    print("Error: Please enter a number between 1 and 6.")
            except ValueError:
                print("Error: Please enter a valid number.")
            except KeyboardInterrupt:
                print("\n\nExiting application...")
                sys.exit(0)

    def add_todo(self):
        """Handle adding a new todo."""
        print("\n--- Add New Todo ---")
        try:
            description = input("Enter todo description: ").strip()
            if not description:
                print("Error: Todo description cannot be empty.")
                return

            todo = self.service.add_todo(description)
            print(f"Successfully added todo: {todo}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def view_todos(self):
        """Handle viewing all todos."""
        print("\n--- All Todos ---")
        todos = self.service.get_all_todos()

        if not todos:
            print("No todos found.")
            return

        for todo in todos:
            print(todo)

    def update_todo(self):
        """Handle updating an existing todo."""
        print("\n--- Update Todo ---")
        todos = self.service.get_all_todos()

        if not todos:
            print("No todos to update.")
            return

        print("Current todos:")
        for todo in todos:
            print(todo)

        try:
            todo_id_input = input("\nEnter the ID of the todo to update: ").strip()
            if not todo_id_input:
                print("Error: Todo ID cannot be empty.")
                return

            todo_id = int(todo_id_input)
            todo = self.service.get_todo_by_id(todo_id)

            if not todo:
                print(f"Error: Todo with ID {todo_id} not found.")
                return

            new_description = input(f"Enter new description for todo {todo_id}: ").strip()
            if not new_description:
                print("Error: New description cannot be empty.")
                return

            updated_todo = self.service.update_todo(todo_id, new_description)
            if updated_todo:
                print(f"Successfully updated todo: {updated_todo}")
            else:
                print(f"Failed to update todo with ID {todo_id}.")
        except ValueError:
            print("Error: Please enter a valid todo ID (number).")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def delete_todo(self):
        """Handle deleting a todo."""
        print("\n--- Delete Todo ---")
        todos = self.service.get_all_todos()

        if not todos:
            print("No todos to delete.")
            return

        print("Current todos:")
        for todo in todos:
            print(todo)

        try:
            todo_id_input = input("\nEnter the ID of the todo to delete: ").strip()
            if not todo_id_input:
                print("Error: Todo ID cannot be empty.")
                return

            todo_id = int(todo_id_input)
            todo = self.service.get_todo_by_id(todo_id)

            if not todo:
                print(f"Error: Todo with ID {todo_id} not found.")
                return

            success = self.service.delete_todo(todo_id)
            if success:
                print(f"Successfully deleted todo with ID {todo_id}.")
            else:
                print(f"Failed to delete todo with ID {todo_id}.")
        except ValueError:
            print("Error: Please enter a valid todo ID (number).")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def mark_todo_status(self):
        """Handle marking a todo as complete/incomplete."""
        print("\n--- Mark Todo Complete/Incomplete ---")
        todos = self.service.get_all_todos()

        if not todos:
            print("No todos to mark.")
            return

        print("Current todos:")
        for todo in todos:
            print(todo)

        try:
            todo_id_input = input("\nEnter the ID of the todo to mark: ").strip()
            if not todo_id_input:
                print("Error: Todo ID cannot be empty.")
                return

            todo_id = int(todo_id_input)
            todo = self.service.get_todo_by_id(todo_id)

            if not todo:
                print(f"Error: Todo with ID {todo_id} not found.")
                return

            current_status = "complete" if todo.completed else "incomplete"
            new_status = "incomplete" if todo.completed else "complete"

            print(f"Current status: {current_status}")
            confirm = input(f"Do you want to mark this todo as {new_status}? (y/n): ").strip().lower()

            if confirm in ['y', 'yes']:
                if todo.completed:
                    updated_todo = self.service.mark_todo_incomplete(todo_id)
                else:
                    updated_todo = self.service.mark_todo_complete(todo_id)

                if updated_todo:
                    new_status_text = "complete" if updated_todo.completed else "incomplete"
                    print(f"Successfully marked todo as {new_status_text}: {updated_todo}")
                else:
                    print(f"Failed to update todo status for ID {todo_id}.")
            else:
                print("Operation cancelled.")
        except ValueError:
            print("Error: Please enter a valid todo ID (number).")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Console Application!")
        print("Manage your tasks efficiently with this simple tool.")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.add_todo()
            elif choice == 2:
                self.view_todos()
            elif choice == 3:
                self.update_todo()
            elif choice == 4:
                self.delete_todo()
            elif choice == 5:
                self.mark_todo_status()
            elif choice == 6:
                print("\nThank you for using the Todo Console Application!")
                print("Goodbye!")
                break

            # Pause to let user see results before showing menu again
            input("\nPress Enter to continue...")


def main():
    """Entry point for the application."""
    try:
        app = TodoApp()
        app.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted. Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        print("Application terminating.")
        sys.exit(1)


if __name__ == "__main__":
    main()