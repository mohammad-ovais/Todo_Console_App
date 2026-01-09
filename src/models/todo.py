"""
Todo data model representing a task with a unique identifier, text description, and completion status.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Todo:
    """
    Represents a todo item with an ID, description, and completion status.

    Attributes:
        id (int): Unique identifier for the todo item
        description (str): Text description of the task
        completed (bool): Status indicating whether the task is completed
    """
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        """Validate the todo attributes after initialization."""
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError(f"ID must be a positive integer, got {self.id}")

        if not isinstance(self.description, str) or not self.description.strip():
            raise ValueError(f"Description must be a non-empty string, got {repr(self.description)}")

        if not isinstance(self.completed, bool):
            raise ValueError(f"Completed must be a boolean, got {self.completed}")

    def mark_complete(self):
        """Mark the todo as complete."""
        self.completed = True

    def mark_incomplete(self):
        """Mark the todo as incomplete."""
        self.completed = False

    def update_description(self, new_description: str):
        """Update the todo description with validation."""
        if not isinstance(new_description, str) or not new_description.strip():
            raise ValueError(f"Description must be a non-empty string, got {repr(new_description)}")
        self.description = new_description.strip()

    def __str__(self) -> str:
        """Return a string representation of the todo."""
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}. {self.description}"

    def to_dict(self) -> dict:
        """Convert the todo to a dictionary representation."""
        return {
            "id": self.id,
            "description": self.description,
            "completed": self.completed
        }