# Personal Finance Tracker
# This app helps users track daily expenses and income using CLI and GUI interfaces.

from helper import load_data, save_data, add_transaction, display_transactions, calculate_summary, recursive_sum_expenses
from gui import FinanceTrackerGUI
import tkinter as tk
import sys
import os

def can_launch_gui():
    """Check if GUI can be launched (display available)."""
    try:
        import tkinter as tk
        root = tk.Tk()
        root.withdraw()
        root.destroy()
        return True
    except:
        return False

def run_cli():
    # Load existing transactions
    transactions = load_data()

    # Welcome screen
    print("Welcome to Personal Finance Tracker!")
    print("Track your expenses and income easily.")
    print("=" * 40)

    while True:
        print("\nMenu:")
        print("1. Add Transaction")
        print("2. View All Transactions")
        print("3. Show Summary")
        print("4. Launch GUI")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        match choice:
            case '1':
                # Add transaction
                desc = input("Enter description: ").strip()
                category = input("Enter category (Food, Travel, Entertainment, Bills, Salary, Other): ").strip()
                amount = input("Enter amount: ").strip()
                trans_type = input("Enter type (Income/Expense): ").strip()
                add_transaction(transactions, desc, category, amount, trans_type)
            case '2':
                # View transactions
                display_transactions(transactions)
            case '3':
                # Show summary
                total_income, total_expense, balance = calculate_summary(transactions)
                recursive_sum = recursive_sum_expenses(transactions)
                print(f"\nSummary:")
                print(f"Total Income: ${total_income:.2f}")
                print(f"Total Expense: ${total_expense:.2f}")
                print(f"Balance: ${balance:.2f}")
                print(f"Recursive Expense Sum: ${recursive_sum:.2f}")
            case '4':
                # Launch GUI
                try:
                    import tkinter as tk
                    root = tk.Tk()
                    root.lift()
                    root.attributes('-topmost', True)
                    root.focus_force()
                    app = FinanceTrackerGUI(root, transactions)
                    print("GUI launched. Close the window to return to CLI.")
                    root.mainloop()
                    save_data(transactions)  # Save data after GUI closes
                    print("GUI closed. Returning to CLI menu.")
                except ImportError:
                    print("Tkinter is not installed. Please install tkinter to use the GUI.")
                except Exception as e:
                    print(f"Error launching GUI: {e}")
            case '5':
                # Exit
                save_data(transactions)
                print("Data saved. Goodbye!")
                break
            case _:
                print("Invalid choice. Please try again.")

def main():
    # Check if running in VSCode (detect by environment variable or parent process)
    is_vscode = 'VSCODE_PID' in os.environ or 'TERM_PROGRAM' in os.environ

    # Check for command-line arguments
    if len(sys.argv) > 1 and sys.argv[1] == '--cli':
        # Force CLI mode
        run_cli()
        return
    elif len(sys.argv) > 1 and sys.argv[1] == '--gui':
        # Launch GUI directly
        if can_launch_gui():
            transactions = load_data()
            try:
                import tkinter as tk
                root = tk.Tk()
                root.lift()
                root.attributes('-topmost', True)
                root.focus_force()
                app = FinanceTrackerGUI(root, transactions)
                root.mainloop()
                save_data(transactions)  # Save on exit
            except ImportError:
                print("Tkinter is not installed. Please install tkinter to use the GUI.")
            except Exception as e:
                print(f"Error launching GUI: {e}")
        else:
            print("Display not available for GUI. Running in CLI mode.")
            run_cli()
        return

    # Default: Try GUI first, fallback to CLI
    if can_launch_gui():
        try:
            import tkinter as tk
            transactions = load_data()
            root = tk.Tk()
            root.lift()
            root.attributes('-topmost', True)
            root.focus_force()
            root.update_idletasks()
            root.update()
            app = FinanceTrackerGUI(root, transactions)
            root.mainloop()
            save_data(transactions)
        except Exception as e:
            print(f"GUI failed to launch ({e}), running in CLI mode.")
            run_cli()
    else:
        print("Display not available, running in CLI mode.")
        run_cli()

if __name__ == "__main__":
    main()
