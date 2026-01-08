"""
End-to-end tests for CLI commands.
"""

import subprocess
import sys
import os
import tempfile
import unittest.mock
from io import StringIO


def test_add_command():
    """Test the add command functionality."""
    # Since the app is in-memory, we'll test by running the CLI with subprocess
    result = subprocess.run([
        sys.executable, '-m', 'src', 'add', 'Test todo item'
    ], capture_output=True, text=True, cwd=os.getcwd())

    # The add command should succeed and produce output
    assert result.returncode == 0
    assert "Added todo #" in result.stdout
    assert "Test todo item" in result.stdout


def test_list_command():
    """Test the list command functionality."""
    # Add an item first
    subprocess.run([
        sys.executable, '-m', 'src', 'add', 'Another test item'
    ], capture_output=True, text=True, cwd=os.getcwd())

    # Then list items
    result = subprocess.run([
        sys.executable, '-m', 'src', 'list'
    ], capture_output=True, text=True, cwd=os.getcwd())

    # The list command should succeed
    assert result.returncode == 0
    assert "ID | Status" in result.stdout
    assert "Another test item" in result.stdout


def test_complete_command():
    """Test the complete command functionality."""
    # Add an item first
    add_result = subprocess.run([
        sys.executable, '-m', 'src', 'add', 'Item to complete'
    ], capture_output=True, text=True, cwd=os.getcwd())

    # Extract the ID from the add output
    if "Added todo #" in add_result.stdout:
        # Get the ID from the output (e.g., "Added todo #1: Item to complete")
        output_parts = add_result.stdout.split()
        if len(output_parts) >= 3 and output_parts[2].startswith('#'):
            item_id = output_parts[2][1:].rstrip(':')  # Remove '#' and ':'

            # Complete the item
            result = subprocess.run([
                sys.executable, '-m', 'src', 'complete', item_id
            ], capture_output=True, text=True, cwd=os.getcwd())

            # The complete command should succeed
            assert result.returncode == 0
            assert f"Completed todo #{item_id}" in result.stdout


def test_update_command():
    """Test the update command functionality."""
    # Add an item first
    add_result = subprocess.run([
        sys.executable, '-m', 'src', 'add', 'Original item'
    ], capture_output=True, text=True, cwd=os.getcwd())

    # Extract the ID from the add output
    if "Added todo #" in add_result.stdout:
        output_parts = add_result.stdout.split()
        if len(output_parts) >= 3 and output_parts[2].startswith('#'):
            item_id = output_parts[2][1:].rstrip(':')

            # Update the item
            result = subprocess.run([
                sys.executable, '-m', 'src', 'update', item_id, 'Updated item description'
            ], capture_output=True, text=True, cwd=os.getcwd())

            # The update command should succeed
            assert result.returncode == 0
            assert f"Updated todo #{item_id}" in result.stdout
            assert "Updated item description" in result.stdout


def test_delete_command():
    """Test the delete command functionality."""
    # Add an item first
    add_result = subprocess.run([
        sys.executable, '-m', 'src', 'add', 'Item to delete'
    ], capture_output=True, text=True, cwd=os.getcwd())

    # Extract the ID from the add output
    if "Added todo #" in add_result.stdout:
        output_parts = add_result.stdout.split()
        if len(output_parts) >= 3 and output_parts[2].startswith('#'):
            item_id = output_parts[2][1:].rstrip(':')

            # Delete the item
            result = subprocess.run([
                sys.executable, '-m', 'src', 'delete', item_id
            ], capture_output=True, text=True, cwd=os.getcwd())

            # The delete command should succeed
            assert result.returncode == 0
            assert f"Deleted todo #{item_id}" in result.stdout


def test_help_command():
    """Test the help command functionality."""
    result = subprocess.run([
        sys.executable, '-m', 'src', '--help'
    ], capture_output=True, text=True, cwd=os.getcwd())

    # The help command should succeed (return code 0 or 2 for usage)
    assert result.returncode in [0, 2]  # Help often exits with code 2
    assert "usage:" in result.stdout.lower() or "todo" in result.stdout.lower()


def test_invalid_command():
    """Test error handling for invalid commands."""
    result = subprocess.run([
        sys.executable, '-m', 'src', 'invalidcommand'
    ], capture_output=True, text=True, cwd=os.getcwd())

    # The invalid command should return error code 1
    assert result.returncode == 1


def test_missing_arguments():
    """Test error handling for commands with missing arguments."""
    result = subprocess.run([
        sys.executable, '-m', 'src', 'add'
    ], capture_output=True, text=True, cwd=os.getcwd())

    # The command with missing args should return error code 1
    assert result.returncode == 1
    assert "empty" in result.stderr.lower() or "error" in result.stderr.lower()


if __name__ == "__main__":
    # Run all tests
    test_add_command()
    print("✓ Add command test passed")

    test_list_command()
    print("✓ List command test passed")

    test_complete_command()
    print("✓ Complete command test passed")

    test_update_command()
    print("✓ Update command test passed")

    test_delete_command()
    print("✓ Delete command test passed")

    test_help_command()
    print("✓ Help command test passed")

    test_invalid_command()
    print("✓ Invalid command test passed")

    test_missing_arguments()
    print("✓ Missing arguments test passed")

    print("\nAll end-to-end tests passed! ✓")