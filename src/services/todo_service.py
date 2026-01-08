"""
TodoService providing core business logic for todo operations.
"""

import sys
from typing import List, Optional
from ..models.todo_list import TodoList
from ..models.todo_item import TodoItem


class TodoService:
    """
    Core business logic for todo operations including:
    - add: Creates new todo item with unique ID, Completed=False, current timestamp
    - list: Returns all items in collection
    - update: Updates description of existing item
    - complete: Sets completed status of existing item to True
    - delete: Removes item from collection
    """

    def __init__(self):
        """Initialize the service with a TodoList instance."""
        self.todo_list = TodoList()

    def add(self, description: str) -> Optional[TodoItem]:
        """
        Creates new todo item with unique ID, Completed=False, current timestamp.

        Args:
            description: Description text for the new todo item

        Returns:
            TodoItem if successfully created, None otherwise
        """
        # Validate description length (max 1000 chars) and ensure it's not empty
        if not description or len(description) > 1000:
            return None

        # Create a new TodoItem
        item = TodoItem(id=0, description=description, completed=False)  # ID will be assigned by add method

        # Add to the list (this assigns the actual ID)
        if self.todo_list.add(item):
            return item
        return None

    def list_all(self) -> List[TodoItem]:
        """
        Returns all items in collection.

        Returns:
            List[TodoItem]: All items in the collection
        """
        return self.todo_list.list_all()

    def update(self, item_id: int, new_description: str) -> bool:
        """
        Updates description of existing item.

        Args:
            item_id: ID of the item to update
            new_description: New description text

        Returns:
            bool: True if update was successful, False otherwise
        """
        # Validate description length (max 1000 chars)
        if not new_description or len(new_description) > 1000:
            return False

        return self.todo_list.update(item_id, new_description)

    def complete(self, item_id: int) -> bool:
        """
        Sets completed status of existing item to True.

        Args:
            item_id: ID of the item to mark as completed

        Returns:
            bool: True if completion was successful, False otherwise
        """
        return self.todo_list.complete(item_id)

    def delete(self, item_id: int) -> bool:
        """
        Removes item from collection.

        Args:
            item_id: ID of the item to remove

        Returns:
            bool: True if deletion was successful, False otherwise
        """
        return self.todo_list.delete(item_id)

    def get(self, item_id: int) -> Optional[TodoItem]:
        """
        Retrieves item by ID.

        Args:
            item_id: ID of the item to retrieve

        Returns:
            TodoItem if found, None otherwise
        """
        return self.todo_list.get(item_id)

    def is_empty(self) -> bool:
        """
        Check if the todo list is empty.

        Returns:
            bool: True if the list is empty, False otherwise
        """
        return self.todo_list.is_empty()