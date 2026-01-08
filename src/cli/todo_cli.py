"""
Interactive CLI interface with menu-driven commands.
"""

import sys
from typing import Optional
from ..services.todo_service import TodoService


class TodoCLI:
    """
    Interactive CLI interface with menu-driven commands.
    Provides an interactive session where users can perform multiple operations.
    """

    def __init__(self, service: TodoService):
        """Initialize the CLI with a TodoService instance."""
        self.service = service

    def display_menu(self):
        """Display the main menu options."""
        print("\nChoose an option:")
        print("1) Add")
        print("2) List")
        print("3) Update")
        print("4) Complete")
        print("5) Delete")
        print("6) Exit")

    def get_user_input(self, prompt: str) -> str:
        """Get input from the user with a prompt."""
        return input(prompt).strip()

    def _handle_add(self) -> int:
        """Handle the add command in interactive mode."""
        description = self.get_user_input("Enter description: ")

        if not description:
            print("Error: Description cannot be empty")
            return 1

        if len(description) > 1000:
            print("Error: Description too long (max 1000 characters)")
            return 1

        item = self.service.add(description)
        if item:
            print(f"Added todo #{item.id}: {item.description}")
            return 0
        else:
            print("Error: Failed to add todo item")
            return 1

    def _handle_list(self) -> int:
        """Handle the list command in interactive mode."""
        items = self.service.list_all()

        if not items:
            print("No todos found.")
            return 0

        # Print header
        print("ID | Status    | Description")
        print("---|-----------|-------------")

        # Print each item
        for item in items:
            status = "Completed" if item.completed else "Pending"
            print(f"{item.id:2} | {status:9} | {item.description}")

        return 0

    def _handle_update(self) -> int:
        """Handle the update command in interactive mode."""
        try:
            id_str = self.get_user_input("Enter ID to update: ")
            todo_id = int(id_str)
        except ValueError:
            print("Error: Invalid ID format")
            return 1

        new_description = self.get_user_input("Enter new description: ")

        if not new_description:
            print("Error: New description cannot be empty")
            return 1

        if len(new_description) > 1000:
            print("Error: Description too long (max 1000 characters)")
            return 1

        success = self.service.update(todo_id, new_description)
        if success:
            item = self.service.get(todo_id)
            if item:
                print(f"Updated todo #{item.id}: {item.description}")
                return 0
            else:
                print(f"Error: Todo with ID {todo_id} not found after update")
                return 1
        else:
            print(f"Error: Todo with ID {todo_id} not found")
            return 1

    def _handle_complete(self) -> int:
        """Handle the complete command in interactive mode."""
        try:
            id_str = self.get_user_input("Enter ID to complete: ")
            todo_id = int(id_str)
        except ValueError:
            print("Error: Invalid ID format")
            return 1

        item = self.service.get(todo_id)
        if not item:
            print(f"Error: Todo with ID {todo_id} not found")
            return 1

        success = self.service.complete(todo_id)
        if success:
            print(f"Completed todo #{item.id}: {item.description}")
            return 0
        else:
            print(f"Error: Failed to complete todo with ID {todo_id}")
            return 1

    def _handle_delete(self) -> int:
        """Handle the delete command in interactive mode."""
        try:
            id_str = self.get_user_input("Enter ID to delete: ")
            todo_id = int(id_str)
        except ValueError:
            print("Error: Invalid ID format")
            return 1

        item = self.service.get(todo_id)
        if not item:
            print(f"Error: Todo with ID {todo_id} not found")
            return 1

        success = self.service.delete(todo_id)
        if success:
            print(f"Deleted todo #{item.id}: {item.description}")
            return 0
        else:
            print(f"Error: Failed to delete todo with ID {todo_id}")
            return 1

    def run(self) -> int:
        """
        Run the interactive CLI application.

        Returns:
            int: Exit code (0 for success)
        """
        print("Welcome to the CLI Todo Application!")

        while True:
            try:
                self.display_menu()
                choice = self.get_user_input("Enter your choice (1-6): ")

                if choice == '1':
                    self._handle_add()
                elif choice == '2':
                    self._handle_list()
                elif choice == '3':
                    self._handle_update()
                elif choice == '4':
                    self._handle_complete()
                elif choice == '5':
                    self._handle_delete()
                elif choice == '6':
                    print("Goodbye!")
                    break
                else:
                    print("Invalid choice. Please enter a number between 1 and 6.")

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break

        return 0