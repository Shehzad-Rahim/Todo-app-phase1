"""
TodoItem data model representing a single todo item with ID, description, status, and timestamp.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class TodoItem:
    """
    Represents a single todo item with ID, Description, Completed status, and CreatedAt timestamp.
    """

    id: int
    description: str
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        """Initialize the created_at timestamp if not provided."""
        if self.created_at is None:
            self.created_at = datetime.now()

    def validate_description(self) -> bool:
        """
        Validates the description according to the requirements:
        - Must not be empty or None
        - Must be 1000 characters or less
        """
        if not self.description:
            return False
        if len(self.description) > 1000:
            return False
        return True

    def update_description(self, new_description: str) -> bool:
        """
        Updates the description of the todo item after validation.

        Args:
            new_description: The new description text

        Returns:
            bool: True if update was successful, False otherwise
        """
        # Temporarily set new description to validate it
        old_description = self.description
        self.description = new_description

        if not self.validate_description():
            # Restore old description if validation fails
            self.description = old_description
            return False

        return True