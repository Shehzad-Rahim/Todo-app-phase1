"""
TodoList collection representing an ordered collection of TodoItem objects.
"""

from typing import List, Optional
from .todo_item import TodoItem


class TodoList:
    """
    Represents a collection of TodoItem objects.
    """

    def __init__(self):
        """Initialize an empty TodoList with ID counter starting at 1."""
        self.items: List[TodoItem] = []
        self.next_id: int = 1

    def add(self, item: TodoItem) -> bool:
        """
        Adds item to collection with unique ID.

        Args:
            item: TodoItem to add to the collection

        Returns:
            bool: True if item was successfully added, False otherwise
        """
        # Validate the item before adding
        if not item.validate_description():
            return False

        # Assign the next available ID
        item.id = self.next_id
        self.items.append(item)
        self.next_id += 1
        return True

    def get(self, item_id: int) -> Optional[TodoItem]:
        """
        Retrieves item by ID, returns None if not found.

        Args:
            item_id: ID of the item to retrieve

        Returns:
            TodoItem if found, None otherwise
        """
        for item in self.items:
            if item.id == item_id:
                return item
        return None

    def update(self, item_id: int, new_description: str) -> bool:
        """
        Updates description of existing item.

        Args:
            item_id: ID of the item to update
            new_description: New description text

        Returns:
            bool: True if update was successful, False otherwise
        """
        item = self.get(item_id)
        if item is None:
            return False

        return item.update_description(new_description)

    def complete(self, item_id: int) -> bool:
        """
        Sets completed status of existing item to True.

        Args:
            item_id: ID of the item to mark as completed

        Returns:
            bool: True if completion was successful, False otherwise
        """
        item = self.get(item_id)
        if item is None:
            return False

        item.completed = True
        return True

    def delete(self, item_id: int) -> bool:
        """
        Removes item from collection.

        Args:
            item_id: ID of the item to remove

        Returns:
            bool: True if deletion was successful, False otherwise
        """
        item = self.get(item_id)
        if item is None:
            return False

        self.items.remove(item)
        return True

    def list_all(self) -> List[TodoItem]:
        """
        Returns all items in collection.

        Returns:
            List[TodoItem]: All items in the collection
        """
        return self.items.copy()  # Return a copy to prevent external modification

    def is_empty(self) -> bool:
        """
        Check if the todo list is empty.

        Returns:
            bool: True if the list is empty, False otherwise
        """
        return len(self.items) == 0