"""
Entry point for the CLI Todo Application.
"""

import sys
import os

# Add the src directory to the Python path to allow imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from .services.todo_service import TodoService
from .cli.todo_cli import TodoCLI


def main():
    """
    Main entry point for the CLI Todo Application.
    Creates the service and CLI, then runs the application.
    """
    # Create the service instance
    service = TodoService()

    # Create the CLI instance with the service
    cli = TodoCLI(service)

    # Run the interactive CLI application and exit with the returned code
    exit_code = cli.run()
    sys.exit(exit_code)


if __name__ == "__main__":
    main()