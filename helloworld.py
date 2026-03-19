#!/usr/bin/env python3
"""
A simple Hello World program for demonstration purposes.

This script demonstrates basic Python syntax including:
- Function definitions
- The if __name__ == "__main__" idiom
- f-string formatting (Python 3.6+)
"""

def main() -> None:
    """Print a greeting to the console."""
    name = "World"
    print(f"Hello, {name}!")

if __name__ == "__main__":
    main()
