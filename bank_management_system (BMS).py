"""
BANK ACCOUNT MANAGEMENT SYSTEM
==============================
A beginner-friendly single-file Python project using Tkinter and CSV files.

Run:
    python bank_management.py

CSV files are created automatically in the same folder as this program:
    accounts.csv       -> username, password, balance
    transactions.csv   -> username, transaction type, amount, balance, date/time

Educational project notes:
- This is a local demonstration, not a real banking application.
- Passwords are stored as plain text because this project specifically
  demonstrates CSV persistence. Never store real passwords this way.
- Data is saved after every account or transaction operation.
- Each logged-in user can see only their own transaction history.
"""

import csv
import os
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime


# ---------------------------------------------------------------------------
# CSV file names and application settings
# ---------------------------------------------------------------------------

ACCOUNTS_FILE = "accounts.csv"
TRANSACTIONS_FILE = "transactions.csv"
ANNUAL_INTEREST_RATE = 0.05  # 5% annual interest rate


# ---------------------------------------------------------------------------
# Banking logic
# ---------------------------------------------------------------------------

class Bank:
    """Handles account creation, login, deposits, withdrawals and CSV data."""

    def __init__(self):
        # Dictionary structure: {username: {"password": str, "balance": float}}
        self.accounts = {}
        self.load_accounts()
        self.ensure_transaction_file()

    def ensure_transaction_file(self):
        """Create the transaction CSV with headings if it does not exist."""
        if not os.path.exists(TRANSACTIONS_FILE):
            with open(TRANSACTIONS_FILE, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(
                    ["Username", "Transaction Type", "Amount", "Balance", "Date/Time"]
                )

    def load_accounts(self):
        """Load all previously saved accounts and balances from the CSV file."""
        if not os.path.exists(ACCOUNTS_FILE):
            with open(ACCOUNTS_FILE, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["Username", "Password", "Balance"])
            return

        try:
            with open(ACCOUNTS_FILE, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    username = row.get("Username", "").strip()
                    password = row.get("Password", "")
                    if not username:
                        continue
                    try:
                        balance = float(row.get("Balance", 0))
                    except (TypeError, ValueError):
                        balance = 0.0
                    self.accounts[username] = {
                        "password": password,
                        "balance": balance
                    }
        except (OSError, csv.Error) as error:
            messagebox.showerror(
                "CSV loading error",
                f"Could not load account data:\n{error}"
            )

    def save_accounts(self):
        """Write all accounts to CSV, replacing the old saved account list."""
        try:
            with open(ACCOUNTS_FILE, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(["Username", "Password", "Balance"])
                for username, details in self.accounts.items():
                    writer.writerow([
                        username,
                        details["password"],
                        f"{details['balance']:.2f}"
                    ])
        except OSError as error:
            raise RuntimeError(f"Could not save accounts: {error}") from error

    def create_account(self, username, password, opening_balance):
        """Create a new account after validating its details."""
        username = username.strip()

        if not username or not password:
            raise ValueError("Username and password are required.")
        if len(username) < 4:
            raise ValueError("Username must contain at least 4 characters.")
        if len(password) < 6:
            raise ValueError("Password must contain at least 6 characters.")
        if username in self.accounts:
            raise ValueError("This username already exists.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")

        self.accounts[username] = {
            "password": password,
            "balance": float(opening_balance)
        }

        try:
            self.save_accounts()
            if opening_balance > 0:
                self.add_transaction(username, "Opening Deposit", opening_balance)
        except Exception:
            # Undo the in-memory account if saving fails.
            self.accounts.pop(username, None)
            raise

    def login(self, username, password):
        """Return True only when username and password match."""
        account = self.accounts.get(username.strip())
        return account is not None and account["password"] == password

    def get_balance(self, username):
        """Return the current balance of a known account."""
        if username not in self.accounts:
            raise ValueError("Account not found.")
        return self.accounts[username]["balance"]

    def add_transaction(self, username, transaction_type, amount):
        """Append a transaction to CSV using the latest account balance."""
        self.ensure_transaction_file()
        balance = self.get_balance(username)
        try:
            with open(TRANSACTIONS_FILE, "a", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([
                    username,
                    transaction_type,
                    f"{amount:.2f}",
                    f"{balance:.2f}",
                    datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                ])
        except OSError as error:
            raise RuntimeError(f"Could not save transaction: {error}") from error

    def deposit(self, username, amount):
        """Add money to an account and record the deposit."""
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")

        old_balance = self.get_balance(username)
        self.accounts[username]["balance"] = old_balance + amount

        try:
            self.save_accounts()
            self.add_transaction(username, "Deposit", amount)
        except Exception:
            self.accounts[username]["balance"] = old_balance
            self.save_accounts()
            raise

        return self.accounts[username]["balance"]

    def withdraw(self, username, amount):
        """Withdraw money if the account has enough balance."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")

        old_balance = self.get_balance(username)
        if amount > old_balance:
            raise ValueError("Insufficient balance for this withdrawal.")

        self.accounts[username]["balance"] = old_balance - amount

        try:
            self.save_accounts()
            self.add_transaction(username, "Withdrawal", amount)
        except Exception:
            self.accounts[username]["balance"] = old_balance
            self.save_accounts()
            raise

        return self.accounts[username]["balance"]

    def get_transactions(self, username):
        """Return only the specified user's transactions, oldest first."""
        transactions = []
        if not os.path.exists(TRANSACTIONS_FILE):
            return transactions

        try:
            with open(TRANSACTIONS_FILE, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if row.get("Username") == username:
                        transactions.append(row)
        except (OSError, csv.Error) as error:
            raise RuntimeError(f"Could not read transactions: {error}") from error

        return transactions

    def delete_account(self, username):
        """Delete an account and rewrite the transaction CSV without its rows."""
        if username not in self.accounts:
            raise ValueError("Account not found.")

        del self.accounts[username]
        self.save_accounts()

        all_rows = []
        if os.path.exists(TRANSACTIONS_FILE):
            with open(TRANSACTIONS_FILE, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                all_rows = [
                    row for row in reader if row.get("Username") != username
                ]

        with open(TRANSACTIONS_FILE, "w", newline="", encoding="utf-8") as file:
            fieldnames = [
                "Username", "Transaction Type", "Amount", "Balance", "Date/Time"
            ]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(all_rows)

    def calculate_interest(self, username):
        """Calculate simple interest for one year at the configured annual rate."""
        balance = self.get_balance(username)
        return balance * ANNUAL_INTEREST_RATE


# ---------------------------------------------------------------------------
# Tkinter user interface
# ---------------------------------------------------------------------------

class BankApp:
    """Builds the GUI and connects buttons to the Bank class methods."""

    def __init__(self, root):
        self.root = root
        self.root.title("Bank Account Management System")
        self.root.geometry("900x650")
        self.root.minsize(760, 580)

        self.bank = Bank()
        self.current_user = None

        self.configure_styles()
        self.show_login_screen()

    def configure_styles(self):
        """Set a clean ttk theme, fonts, colours and widget spacing."""
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        self.root.configure(bg="#eef2f7")
        style.configure("TFrame", background="#eef2f7")
        style.configure("Card.TFrame", background="white")
        style.configure("TLabel", background="#eef2f7",
                        font=("Segoe UI", 10))
        style.configure("Title.TLabel", background="#eef2f7",
                        foreground="#183153", font=("Segoe UI", 22, "bold"))
        style.configure("Subtitle.TLabel", background="#eef2f7",
                        foreground="#596579", font=("Segoe UI", 10))
        style.configure("CardTitle.TLabel", background="white",
                        foreground="#183153", font=("Segoe UI", 13, "bold"))
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=8)
        style.configure("Primary.TButton", background="#1769aa",
                        foreground="white")
        style.map("Primary.TButton",
                  background=[("active", "#0d4f83")],
                  foreground=[("active", "white")])
        style.configure("Danger.TButton", background="#b42318",
                        foreground="white")
        style.map("Danger.TButton",
                  background=[("active", "#8f1b13")],
                  foreground=[("active", "white")])
        style.configure("TEntry", padding=7)
        style.configure("Treeview", rowheight=27, font=("Segoe UI", 9))
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"))
        style.configure("TLabelframe", background="#eef2f7", padding=10)
        style.configure("TLabelframe.Label", font=("Segoe UI", 10, "bold"),
                        foreground="#183153")

    def clear_screen(self):
        """Remove all widgets from the root window."""
        for widget in self.root.winfo_children():
            widget.destroy()

    def make_heading(self, parent, subtitle):
        """Display the common app title and a short subtitle."""
        ttk.Label(parent, text="BANK ACCOUNT MANAGEMENT",
                  style="Title.TLabel").pack(anchor="w")
        ttk.Label(parent, text=subtitle,
                  style="Subtitle.TLabel").pack(anchor="w", pady=(3, 15))

    # ----------------------------- Login screen ----------------------------

    def show_login_screen(self):
        """Display login fields, show-password option and account creation."""
        self.clear_screen()
        page = ttk.Frame(self.root, padding=30)
        page.pack(fill="both", expand=True)

        self.make_heading(page, "Securely manage your personal account")

        card = ttk.Frame(page, style="Card.TFrame", padding=28)
        card.pack(pady=35, ipadx=25, ipady=12)

        ttk.Label(card, text="Welcome Back",
                  style="CardTitle.TLabel").grid(
                      row=0, column=0, columnspan=2, sticky="w", pady=(0, 18))

        ttk.Label(card, text="Username", background="white").grid(
            row=1, column=0, sticky="w", padx=7, pady=7)
        self.login_username = tk.StringVar()
        ttk.Entry(card, textvariable=self.login_username, width=30).grid(
            row=1, column=1, padx=7, pady=7)

        ttk.Label(card, text="Password", background="white").grid(
            row=2, column=0, sticky="w", padx=7, pady=7)
        self.login_password = tk.StringVar()
        self.login_password_entry = ttk.Entry(
            card, textvariable=self.login_password, show="*", width=30)
        self.login_password_entry.grid(row=2, column=1, padx=7, pady=7)

        self.show_password_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(
            card, text="Show password", variable=self.show_password_var,
            command=self.toggle_password
        ).grid(row=3, column=1, sticky="w", padx=7, pady=3)

        ttk.Button(card, text="Login", style="Primary.TButton",
                   command=self.login).grid(
                       row=4, column=0, columnspan=2, sticky="ew",
                       padx=7, pady=(15, 7))
        ttk.Button(card, text="Create New Account",
                   command=self.show_create_account_window).grid(
                       row=5, column=0, columnspan=2, sticky="ew", padx=7)

        ttk.Label(
            page,
            text="Your account data is loaded automatically from CSV files.",
            style="Subtitle.TLabel"
        ).pack(anchor="center", pady=10)

    def toggle_password(self):
        """Switch the password field between hidden and visible."""
        self.login_password_entry.configure(
            show="" if self.show_password_var.get() else "*"
        )

    def login(self):
        """Validate login details and open the dashboard."""
        username = self.login_username.get().strip()
        password = self.login_password.get()

        if not username or not password:
            messagebox.showerror("Login error", "Enter username and password.")
            return
        if not self.bank.login(username, password):
            messagebox.showerror(
                "Login failed", "Invalid username or password."
            )
            return

        self.current_user = username
        messagebox.showinfo("Login successful", f"Welcome, {username}!")
        self.show_dashboard()

    # ------------------------- Account creation ----------------------------

    def show_create_account_window(self):
        """Open a separate window for creating a new account."""
        window = tk.Toplevel(self.root)
        window.title("Create New Account")
        window.geometry("410x350")
        window.resizable(False, False)
        window.transient(self.root)
        window.grab_set()

        frame = ttk.Frame(window, padding=22)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="Create Your Account",
                  style="Heading.TLabel").pack(anchor="w", pady=(0, 15))

        username_var = tk.StringVar()
        password_var = tk.StringVar()
        balance_var = tk.StringVar(value="0")

        self.add_labeled_entry(frame, "Username", username_var)
        self.add_labeled_entry(frame, "Password (minimum 6 characters)",
                               password_var, show="*")
        self.add_labeled_entry(frame, "Opening Balance (₹)", balance_var)

        def submit():
            """Validate form data and call the banking account method."""
            try:
                opening_balance = float(balance_var.get().strip())
                if opening_balance < 0:
                    raise ValueError("Opening balance cannot be negative.")
                self.bank.create_account(
                    username_var.get(), password_var.get(), opening_balance
                )
                messagebox.showinfo(
                    "Account created",
                    "Account created and saved successfully."
                )
                window.destroy()
            except ValueError as error:
                messagebox.showerror("Invalid account details", str(error))
            except Exception as error:
                messagebox.showerror("Saving error", str(error))

        ttk.Button(frame, text="Create Account", style="Primary.TButton",
                   command=submit).pack(fill="x", pady=(18, 5))

    def add_labeled_entry(self, parent, label_text, variable, show=None):
        """Create a label and entry in a consistent vertical layout."""
        ttk.Label(parent, text=label_text).pack(anchor="w", pady=(6, 3))
        entry = ttk.Entry(parent, textvariable=variable, show=show)
        entry.pack(fill="x")
        return entry

    # ------------------------------ Dashboard ------------------------------

    def show_dashboard(self):
        """Display account summary and all banking actions."""
        self.clear_screen()
        page = ttk.Frame(self.root, padding=22)
        page.pack(fill="both", expand=True)

        header = ttk.Frame(page)
        header.pack(fill="x")
        ttk.Label(header, text="Account Dashboard",
                  style="Title.TLabel").pack(side="left")
        ttk.Button(header, text="Logout",
                   command=self.logout).pack(side="right")

        ttk.Label(page, text=f"Welcome, {self.current_user}",
                  font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(5, 12))

        # Balance card.
        balance_card = ttk.Frame(page, style="Card.TFrame", padding=18)
        balance_card.pack(fill="x", pady=(0, 14))
        ttk.Label(balance_card, text="CURRENT ACCOUNT BALANCE",
                  background="white", foreground="#64748b",
                  font=("Segoe UI", 9, "bold")).pack(anchor="w")
        self.balance_label = ttk.Label(
            balance_card, text="", background="white",
            foreground="#1769aa", font=("Segoe UI", 25, "bold")
        )
        self.balance_label.pack(anchor="w", pady=(4, 0))
        self.refresh_balance()

        # Deposit and withdrawal controls.
        transaction_frame = ttk.LabelFrame(
            page, text="Deposit / Withdraw Money", padding=14
        )
        transaction_frame.pack(fill="x", pady=(0, 14))

        self.amount_var = tk.StringVar()
        ttk.Label(transaction_frame, text="Amount (₹)").grid(
            row=0, column=0, sticky="w", padx=5, pady=5)
        ttk.Entry(transaction_frame, textvariable=self.amount_var,
                  width=22).grid(row=1, column=0, sticky="ew", padx=5, pady=5)

        ttk.Button(transaction_frame, text="Deposit",
                   style="Primary.TButton",
                   command=self.deposit).grid(
                       row=1, column=1, padx=8, pady=5, sticky="ew")
        ttk.Button(transaction_frame, text="Withdraw",
                   command=self.withdraw).grid(
                       row=1, column=2, padx=8, pady=5, sticky="ew")
        ttk.Button(transaction_frame, text="Check Balance",
                   command=self.check_balance).grid(
                       row=1, column=3, padx=8, pady=5, sticky="ew")

        for column in range(4):
            transaction_frame.columnconfigure(column, weight=1)

        # Additional account options.
        options = ttk.LabelFrame(page, text="Account Services", padding=12)
        options.pack(fill="x", pady=(0, 14))

        ttk.Button(options, text="Mini Statement (Last 5)",
                   command=self.show_mini_statement).grid(
                       row=0, column=0, padx=5, pady=5, sticky="ew")
        ttk.Button(options, text="Full Account Summary",
                   command=self.show_account_summary).grid(
                       row=0, column=1, padx=5, pady=5, sticky="ew")
        ttk.Button(options, text="Calculate 5% Annual Interest",
                   command=self.show_interest).grid(
                       row=0, column=2, padx=5, pady=5, sticky="ew")
        ttk.Button(options, text="Delete Account",
                   style="Danger.TButton",
                   command=self.confirm_delete_account).grid(
                       row=0, column=3, padx=5, pady=5, sticky="ew")

        for column in range(4):
            options.columnconfigure(column, weight=1)

        ttk.Label(
            page,
            text="Transactions are stored in transactions.csv. "
                 "Only your own transactions are displayed.",
            style="Subtitle.TLabel"
        ).pack(anchor="w", pady=(4, 0))

    def refresh_balance(self):
        """Update the large balance label on the dashboard."""
        balance = self.bank.get_balance(self.current_user)
        self.balance_label.configure(text=f"₹ {balance:,.2f}")

    def logout(self):
        """Log out the current user and return to the login screen."""
        self.current_user = None
        self.show_login_screen()

    # ------------------------- Transaction operations ---------------------

    def read_amount(self):
        """Read and validate the amount entered on the dashboard."""
        text = self.amount_var.get().strip()
        if not text:
            raise ValueError("Please enter an amount.")
        try:
            amount = float(text)
        except ValueError:
            raise ValueError("Amount must be a valid number.")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if not amount < float("inf"):
            raise ValueError("Enter a valid finite amount.")
        return round(amount, 2)

    def deposit(self):
        """Deposit money and show the resulting balance."""
        try:
            amount = self.read_amount()
            new_balance = self.bank.deposit(self.current_user, amount)
            self.amount_var.set("")
            self.refresh_balance()
            messagebox.showinfo(
                "Deposit successful",
                f"₹{amount:,.2f} deposited successfully.\n"
                f"New balance: ₹{new_balance:,.2f}"
            )
        except ValueError as error:
            messagebox.showerror("Deposit error", str(error))
        except Exception as error:
            messagebox.showerror("Deposit error", str(error))

    def withdraw(self):
        """Withdraw money if sufficient balance is available."""
        try:
            amount = self.read_amount()
            new_balance = self.bank.withdraw(self.current_user, amount)
            self.amount_var.set("")
            self.refresh_balance()
            messagebox.showinfo(
                "Withdrawal successful",
                f"₹{amount:,.2f} withdrawn successfully.\n"
                f"New balance: ₹{new_balance:,.2f}"
            )
        except ValueError as error:
            messagebox.showerror("Withdrawal error", str(error))
        except Exception as error:
            messagebox.showerror("Withdrawal error", str(error))

    def check_balance(self):
        """Show the current user's account balance."""
        balance = self.bank.get_balance(self.current_user)
        self.refresh_balance()
        messagebox.showinfo(
            "Balance enquiry", f"Your current balance is ₹{balance:,.2f}."
        )

    # ----------------------------- Mini statement --------------------------

    def show_mini_statement(self):
        """Show the last five transactions in a separate scrollable window."""
        transactions = self.bank.get_transactions(self.current_user)
        last_five = transactions[-5:]

        window = tk.Toplevel(self.root)
        window.title("Mini Statement")
        window.geometry("700x360")
        window.transient(self.root)

        frame = ttk.Frame(window, padding=16)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text=f"Mini Statement — {self.current_user}",
                  style="Heading.TLabel").pack(anchor="w", pady=(0, 10))

        list_frame = ttk.Frame(frame)
        list_frame.pack(fill="both", expand=True)

        scrollbar = ttk.Scrollbar(list_frame, orient="vertical")
        statement_list = tk.Listbox(
            list_frame, yscrollcommand=scrollbar.set,
            font=("Consolas", 10), height=10,
            borderwidth=1, relief="solid"
        )
        scrollbar.configure(command=statement_list.yview)
        statement_list.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        if not last_five:
            statement_list.insert("end", "No transactions found.")
        else:
            for transaction in reversed(last_five):
                line = (
                    f"{transaction['Date/Time']} | "
                    f"{transaction['Transaction Type']:<16} | "
                    f"Amount: ₹{float(transaction['Amount']):>10,.2f} | "
                    f"Balance: ₹{float(transaction['Balance']):>10,.2f}"
                )
                statement_list.insert("end", line)

        ttk.Button(frame, text="Close", command=window.destroy).pack(
            anchor="e", pady=(10, 0)
        )

    # ------------------------------ Reports --------------------------------

    def show_account_summary(self):
        """Display username, current balance and transaction count."""
        balance = self.bank.get_balance(self.current_user)
        transactions = self.bank.get_transactions(self.current_user)
        summary = (
            f"Username: {self.current_user}\n"
            f"Current Balance: ₹{balance:,.2f}\n"
            f"Transaction Count: {len(transactions)}"
        )
        messagebox.showinfo("Account Summary", summary)

    def show_interest(self):
        """Calculate and display one year's simple interest at 5%."""
        balance = self.bank.get_balance(self.current_user)
        interest = self.bank.calculate_interest(self.current_user)
        messagebox.showinfo(
            "Annual Interest Calculation",
            f"Annual interest rate: {ANNUAL_INTEREST_RATE * 100:.2f}%\n"
            f"Current balance: ₹{balance:,.2f}\n"
            f"Interest for one year: ₹{interest:,.2f}\n"
            f"Balance after one year (if unchanged): "
            f"₹{balance + interest:,.2f}\n\n"
            "This is an estimate using simple interest, not a bank credit."
        )

    # ------------------------------ Delete ---------------------------------

    def confirm_delete_account(self):
        """Ask for confirmation before deleting account and its history."""
        answer = messagebox.askyesno(
            "Delete account",
            "Are you sure you want to permanently delete your account?\n"
            "Your account and transaction history will be removed."
        )
        if not answer:
            return

        try:
            self.bank.delete_account(self.current_user)
            messagebox.showinfo(
                "Account deleted",
                "Your account and transaction history were deleted."
            )
            self.current_user = None
            self.show_login_screen()
        except Exception as error:
            messagebox.showerror("Delete error", str(error))


# ---------------------------------------------------------------------------
# Start the application
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    root = tk.Tk()
    app = BankApp(root)
    root.mainloop()
