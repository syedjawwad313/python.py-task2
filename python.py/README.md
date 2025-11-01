# Personal Finance Tracker

A simple Python application to track daily expenses and income using both CLI and GUI interfaces.

## Features

- **Add Transactions**: Input description, category, amount, and type (Income/Expense).
- **View Transactions**: Display all transactions in a list.
- **Summaries**: View total income, total expenses, balance, and recursive expense sum.
- **GUI Interface**: User-friendly Tkinter GUI for adding, viewing, and deleting transactions.
- **Data Persistence**: Transactions are saved to and loaded from a JSON file.
- **Exception Handling**: Validates inputs and handles errors gracefully.
- **Recursion**: Implements a recursive function to sum expenses.

## Concepts Applied

- Variables, Data Types, Input/Output
- Operators
- If-Else, Loops, Break/Continue, Match-Case
- Functions, Recursion, Variable Scope
- Lists (Dictionaries), Strings
- Exception Handling
- GUI using Tkinter

## How to Run

1. Ensure Python 3.x is installed.
2. Run `python main.py` from the command line.
3. Follow the CLI menu or launch the GUI.

## Usage

- **CLI Menu**:
  - 1: Add Transaction
  - 2: View All Transactions
  - 3: Show Summary
  - 4: Launch GUI
  - 5: Exit

- **GUI**:
  - Fill in the fields and click "Add Transaction".
  - View transactions in the listbox.
  - Select and delete transactions.
  - View summaries in the text area.

## File Structure

- `main.py`: Entry point with CLI interface.
- `helper.py`: Utility functions for data handling and calculations.
- `gui.py`: Tkinter GUI implementation.
- `data.json`: JSON file for storing transactions.
- `README.md`: This file.
