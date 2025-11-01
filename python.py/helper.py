import json
import os

# Global variable for data file
DATA_FILE = 'data.json'

def load_data():
    """
    Load transactions from data.json file.
    Returns a list of transaction dictionaries.
    """
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("Error: Invalid JSON in data file. Starting with empty data.")
            return []
    return []

def save_data(transactions):
    """
    Save transactions to data.json file.
    """
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(transactions, f, indent=4)
    except Exception as e:
        print(f"Error saving data: {e}")

def add_transaction(transactions, description, category, amount, trans_type):
    """
    Add a new transaction to the list with validation.
    """
    try:
        # Validate inputs
        if not description.strip():
            raise ValueError("Description cannot be empty.")
        if len(description) > 100:
            raise ValueError("Description too long (max 100 characters).")
        description = description.capitalize()

        valid_categories = ['Food', 'Travel', 'Entertainment', 'Bills', 'Salary', 'Other']
        if category not in valid_categories:
            raise ValueError(f"Invalid category. Choose from: {', '.join(valid_categories)}")

        amount = float(amount)
        if amount <= 0:
            raise ValueError("Amount must be positive.")

        if trans_type not in ['Income', 'Expense']:
            raise ValueError("Type must be 'Income' or 'Expense'.")

        # Create transaction dict
        transaction = {
            'description': description,
            'category': category,
            'amount': amount,
            'type': trans_type
        }
        transactions.append(transaction)
        print("Transaction added successfully!")

    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")

def display_transactions(transactions):
    """
    Display all transactions in a formatted way.
    """
    if not transactions:
        print("No transactions to display.")
        return

    print("\n--- All Transactions ---")
    for i, t in enumerate(transactions, 1):
        print(f"{i}. {t['description']} - {t['category']} - {t['type']}: ${t['amount']:.2f}")
    print("------------------------\n")

def calculate_summary(transactions):
    """
    Calculate and return total income, expense, and balance.
    """
    total_income = sum(t['amount'] for t in transactions if t['type'] == 'Income')
    total_expense = sum(t['amount'] for t in transactions if t['type'] == 'Expense')
    balance = total_income - total_expense
    return total_income, total_expense, balance

def recursive_sum_expenses(transactions, index=0):
    """
    Recursively sum all expense amounts.
    """
    if index >= len(transactions):
        return 0
    if transactions[index]['type'] == 'Expense':
        return transactions[index]['amount'] + recursive_sum_expenses(transactions, index + 1)
    return recursive_sum_expenses(transactions, index + 1)
