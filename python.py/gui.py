import tkinter as tk
from tkinter import ttk, messagebox
import csv
from helper import add_transaction, display_transactions, calculate_summary, recursive_sum_expenses

class FinanceTrackerGUI:
    def __init__(self, root, transactions):
        self.root = root
        self.transactions = transactions
        self.root.title("Personal Finance Tracker")
        self.root.geometry("700x600")
        self.root.configure(bg='#f0f0f0')

        # Style
        style = ttk.Style()
        style.configure('TFrame', background='#f0f0f0')
        style.configure('TLabel', background='#f0f0f0', font=('Arial', 10))
        style.configure('TButton', font=('Arial', 10))

        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Create frames
        self.input_frame = ttk.LabelFrame(main_frame, text="Add Transaction", padding=(10, 5))
        self.input_frame.pack(fill=tk.X, pady=5)

        self.view_frame = ttk.LabelFrame(main_frame, text="Transactions", padding=(10, 5))
        self.view_frame.pack(fill=tk.BOTH, expand=True, pady=5)

        self.filter_frame = ttk.Frame(main_frame)
        self.filter_frame.pack(fill=tk.X, pady=5)

        self.summary_frame = ttk.LabelFrame(main_frame, text="Summary", padding=(10, 5))
        self.summary_frame.pack(fill=tk.X, pady=5)

        # Input fields
        ttk.Label(self.input_frame, text="Description:").grid(row=0, column=0, sticky=tk.W, padx=5, pady=2)
        self.desc_entry = ttk.Entry(self.input_frame, width=30)
        self.desc_entry.grid(row=0, column=1, padx=5, pady=2)

        ttk.Label(self.input_frame, text="Category:").grid(row=1, column=0, sticky=tk.W, padx=5, pady=2)
        self.category_var = tk.StringVar()
        self.category_combo = ttk.Combobox(self.input_frame, textvariable=self.category_var,
                                           values=['Food', 'Travel', 'Entertainment', 'Bills', 'Salary', 'Other'], state='readonly')
        self.category_combo.grid(row=1, column=1, padx=5, pady=2)

        ttk.Label(self.input_frame, text="Amount:").grid(row=2, column=0, sticky=tk.W, padx=5, pady=2)
        self.amount_entry = ttk.Entry(self.input_frame, width=30)
        self.amount_entry.grid(row=2, column=1, padx=5, pady=2)

        ttk.Label(self.input_frame, text="Type:").grid(row=3, column=0, sticky=tk.W, padx=5, pady=2)
        self.type_var = tk.StringVar()
        self.type_combo = ttk.Combobox(self.input_frame, textvariable=self.type_var,
                                       values=['Income', 'Expense'], state='readonly')
        self.type_combo.grid(row=3, column=1, padx=5, pady=2)

        # Buttons
        ttk.Button(self.input_frame, text="Add Transaction", command=self.add_transaction_gui).grid(row=4, column=0, columnspan=2, pady=10)

        # View transactions
        self.transactions_listbox = tk.Listbox(self.view_frame, width=80, height=10, font=('Courier', 9))
        self.transactions_listbox.pack(fill=tk.BOTH, expand=True, pady=5)

        button_frame = ttk.Frame(self.view_frame)
        button_frame.pack(fill=tk.X)
        ttk.Button(button_frame, text="Refresh List", command=self.refresh_list).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Delete Selected", command=self.delete_transaction).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Export to CSV", command=self.export_csv).pack(side=tk.LEFT, padx=5)

        # Filter
        ttk.Label(self.filter_frame, text="Filter by Category:").pack(side=tk.LEFT, padx=5)
        self.filter_var = tk.StringVar(value='All')
        self.filter_combo = ttk.Combobox(self.filter_frame, textvariable=self.filter_var,
                                         values=['All', 'Food', 'Travel', 'Entertainment', 'Bills', 'Salary', 'Other'], state='readonly')
        self.filter_combo.pack(side=tk.LEFT, padx=5)
        ttk.Button(self.filter_frame, text="Apply Filter", command=self.apply_filter).pack(side=tk.LEFT, padx=5)

        # Summary
        self.summary_text = tk.Text(self.summary_frame, height=6, width=80, font=('Courier', 9))
        self.summary_text.pack(fill=tk.X, pady=5)

        ttk.Button(self.summary_frame, text="Show Summary", command=self.show_summary).pack()

        # Initial refresh
        self.refresh_list()
        self.show_summary()

    def add_transaction_gui(self):
        desc = self.desc_entry.get()
        category = self.category_var.get()
        amount = self.amount_entry.get()
        trans_type = self.type_var.get()

        if not all([desc, category, amount, trans_type]):
            messagebox.showerror("Error", "All fields are required!")
            return

        add_transaction(self.transactions, desc, category, amount, trans_type)
        self.refresh_list()
        self.show_summary()
        # Clear fields
        self.desc_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)

    def refresh_list(self):
        self.transactions_listbox.delete(0, tk.END)
        for i, t in enumerate(self.transactions, 1):
            self.transactions_listbox.insert(tk.END, f"{i}. {t['description']} - {t['category']} - {t['type']}: ${t['amount']:.2f}")

    def apply_filter(self):
        filter_category = self.filter_var.get()
        self.transactions_listbox.delete(0, tk.END)
        for i, t in enumerate(self.transactions, 1):
            if filter_category == 'All' or t['category'] == filter_category:
                self.transactions_listbox.insert(tk.END, f"{i}. {t['description']} - {t['category']} - {t['type']}: ${t['amount']:.2f}")

    def delete_transaction(self):
        selected = self.transactions_listbox.curselection()
        if not selected:
            messagebox.showerror("Error", "No transaction selected!")
            return
        index = selected[0]
        del self.transactions[index]
        self.refresh_list()
        self.show_summary()
        messagebox.showinfo("Success", "Transaction deleted!")

    def show_summary(self):
        total_income, total_expense, balance = calculate_summary(self.transactions)
        recursive_expense_sum = recursive_sum_expenses(self.transactions)
        summary = f"Total Income: ${total_income:.2f}\nTotal Expense: ${total_expense:.2f}\nBalance: ${balance:.2f}\nRecursive Expense Sum: ${recursive_expense_sum:.2f}"
        self.summary_text.delete(1.0, tk.END)
        self.summary_text.insert(tk.END, summary)

    def export_csv(self):
        if not self.transactions:
            messagebox.showerror("Error", "No transactions to export!")
            return

        try:
            with open('transactions.csv', 'w', newline='') as csvfile:
                fieldnames = ['description', 'category', 'amount', 'type']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                for transaction in self.transactions:
                    writer.writerow(transaction)
            messagebox.showinfo("Success", "Transactions exported to transactions.csv!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export CSV: {e}")
