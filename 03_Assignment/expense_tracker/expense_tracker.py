"""
====================================================================
 PERSONAL EXPENSE TRACKER
====================================================================
A command-line Python application to log daily expenses, view
spending summaries (by category / overall / time-based), and
persist data to a JSON file so records survive between runs.

Author : (Your Name Here)
Project: VaultofCodes Internship - Python Programming - Mini Project 3
====================================================================
"""

import json
import os
from datetime import datetime, timedelta

# --------------------------------------------------------------
# CONSTANTS
# --------------------------------------------------------------
DATA_FILE = "data/expenses.json"          # file used for persistence
DATE_FORMAT = "%Y-%m-%d"                  # standard date format used everywhere


# --------------------------------------------------------------
# FILE HANDLING FUNCTIONS
# --------------------------------------------------------------
def load_expenses():
    """
    Loads expense records from the JSON data file.
    Returns a list of dictionaries. If the file does not exist
    or is empty/corrupted, returns an empty list.
    """
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            return []
    except (json.JSONDecodeError, FileNotFoundError):
        print("⚠️  Warning: Data file was empty or corrupted. Starting fresh.")
        return []


def save_expenses(expenses):
    """
    Saves the given list of expense dictionaries to the JSON data file.
    Creates the 'data' folder automatically if it doesn't exist.
    """
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=4)


# --------------------------------------------------------------
# VALIDATION HELPERS
# --------------------------------------------------------------
def get_valid_amount():
    """Keeps asking the user until a valid positive amount is entered."""
    while True:
        raw = input("Enter amount (e.g. 250.50): ₹").strip()
        try:
            amount = float(raw)
            if amount <= 0:
                print("❌ Amount must be greater than zero. Try again.")
                continue
            return round(amount, 2)
        except ValueError:
            print("❌ Invalid number. Please enter a numeric amount.")


def get_valid_date():
    """
    Asks the user for a date. Pressing Enter uses today's date.
    Validates the format YYYY-MM-DD.
    """
    while True:
        raw = input(
            f"Enter date (YYYY-MM-DD) or press Enter for today "
            f"[{datetime.now().strftime(DATE_FORMAT)}]: "
        ).strip()

        if raw == "":
            return datetime.now().strftime(DATE_FORMAT)

        try:
            parsed = datetime.strptime(raw, DATE_FORMAT)
            return parsed.strftime(DATE_FORMAT)
        except ValueError:
            print("❌ Invalid date format. Please use YYYY-MM-DD (e.g. 2025-01-31).")


def get_non_empty_string(prompt):
    """Keeps asking until the user provides a non-empty string."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("❌ This field cannot be empty. Please try again.")


# --------------------------------------------------------------
# CORE FEATURES
# --------------------------------------------------------------
def add_expense(expenses):
    """
    Prompts the user for expense details (amount, category, date)
    and appends a new record to the expenses list.
    Each expense is stored as a dictionary:
        { "id": int, "amount": float, "category": str, "date": "YYYY-MM-DD" }
    """
    print("\n----- ADD NEW EXPENSE -----")

    amount = get_valid_amount()
    category = get_non_empty_string("Enter category (e.g. Food, Transport, Entertainment): ").title()
    date = get_valid_date()

    # Generate a simple auto-incrementing ID
    new_id = (max((e["id"] for e in expenses), default=0)) + 1

    expense = {
        "id": new_id,
        "amount": amount,
        "category": category,
        "date": date,
    }

    expenses.append(expense)
    save_expenses(expenses)
    print(f"✅ Expense added successfully! (ID: {new_id})\n")


def view_all_expenses(expenses):
    """Displays every expense record in a neatly formatted table."""
    if not expenses:
        print("\nNo expenses recorded yet.\n")
        return

    print("\n----- ALL EXPENSES -----")
    print(f"{'ID':<5}{'Date':<14}{'Category':<18}{'Amount':>10}")
    print("-" * 47)
    for e in sorted(expenses, key=lambda x: x["date"]):
        print(f"{e['id']:<5}{e['date']:<14}{e['category']:<18}₹{e['amount']:>9.2f}")
    print("-" * 47)


def view_summary(expenses):
    """
    Displays a summary menu allowing the user to view:
      1. Total spending for a specific category
      2. Total overall spending
      3. Spending over time (daily / weekly / monthly)
    """
    if not expenses:
        print("\nNo expenses recorded yet. Add some first!\n")
        return

    while True:
        print("\n----- VIEW SUMMARY -----")
        print("1. Total spending by category")
        print("2. Total overall spending")
        print("3. Spending over time (daily/weekly/monthly)")
        print("4. Back to main menu")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            summary_by_category(expenses)
        elif choice == "2":
            summary_overall(expenses)
        elif choice == "3":
            summary_over_time(expenses)
        elif choice == "4":
            break
        else:
            print("❌ Invalid choice. Please select 1-4.")


def summary_by_category(expenses):
    """Shows total spending grouped by category, and also for one chosen category."""
    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]

    print("\n--- Spending By Category ---")
    for cat, total in sorted(totals.items(), key=lambda x: -x[1]):
        print(f"{cat:<18}₹{total:.2f}")

    # Allow user to look up one specific category
    specific = input("\nEnter a category name to see its total (or press Enter to skip): ").strip().title()
    if specific:
        amount = totals.get(specific, 0)
        print(f"Total spent on '{specific}': ₹{amount:.2f}")


def summary_overall(expenses):
    """Shows the total amount spent across all expenses."""
    total = sum(e["amount"] for e in expenses)
    print(f"\n💰 Total overall spending: ₹{total:.2f}")
    print(f"📊 Number of transactions: {len(expenses)}")
    if expenses:
        print(f"📈 Average expense amount: ₹{total / len(expenses):.2f}")


def summary_over_time(expenses):
    """
    Lets the user view spending totals grouped by day, week, or month.
    """
    print("\n--- Spending Over Time ---")
    print("1. Daily summary")
    print("2. Weekly summary (last 7 days)")
    print("3. Monthly summary")
    choice = input("Choose an option (1-3): ").strip()

    if choice == "1":
        totals = {}
        for e in expenses:
            totals[e["date"]] = totals.get(e["date"], 0) + e["amount"]
        print("\nDate         Amount")
        for date, total in sorted(totals.items()):
            print(f"{date}   ₹{total:.2f}")

    elif choice == "2":
        today = datetime.now()
        week_ago = today - timedelta(days=7)
        total = 0
        for e in expenses:
            e_date = datetime.strptime(e["date"], DATE_FORMAT)
            if week_ago <= e_date <= today:
                total += e["amount"]
        print(f"\n💰 Total spending in the last 7 days: ₹{total:.2f}")

    elif choice == "3":
        totals = {}
        for e in expenses:
            month_key = e["date"][:7]  # "YYYY-MM"
            totals[month_key] = totals.get(month_key, 0) + e["amount"]
        print("\nMonth        Amount")
        for month, total in sorted(totals.items()):
            print(f"{month}       ₹{total:.2f}")
    else:
        print("❌ Invalid choice.")


# --------------------------------------------------------------
# BONUS FEATURES: EDIT / DELETE / CHART
# --------------------------------------------------------------
def delete_expense(expenses):
    """Deletes an expense record by its ID."""
    view_all_expenses(expenses)
    if not expenses:
        return

    try:
        exp_id = int(input("\nEnter the ID of the expense to delete: ").strip())
    except ValueError:
        print("❌ Invalid ID.")
        return

    for e in expenses:
        if e["id"] == exp_id:
            confirm = input(
                f"Are you sure you want to delete '{e['category']}' - ₹{e['amount']} on {e['date']}? (y/n): "
            ).strip().lower()
            if confirm == "y":
                expenses.remove(e)
                save_expenses(expenses)
                print("✅ Expense deleted successfully.")
            else:
                print("Cancelled.")
            return

    print("❌ No expense found with that ID.")


def edit_expense(expenses):
    """Edits the amount, category, or date of an existing expense."""
    view_all_expenses(expenses)
    if not expenses:
        return

    try:
        exp_id = int(input("\nEnter the ID of the expense to edit: ").strip())
    except ValueError:
        print("❌ Invalid ID.")
        return

    for e in expenses:
        if e["id"] == exp_id:
            print(f"\nEditing expense: {e['category']} - ₹{e['amount']} on {e['date']}")
            print("Leave a field blank to keep its current value.")

            new_amount = input(f"New amount [{e['amount']}]: ").strip()
            if new_amount:
                try:
                    e["amount"] = round(float(new_amount), 2)
                except ValueError:
                    print("❌ Invalid amount entered. Keeping old value.")

            new_category = input(f"New category [{e['category']}]: ").strip()
            if new_category:
                e["category"] = new_category.title()

            new_date = input(f"New date [{e['date']}]: ").strip()
            if new_date:
                try:
                    parsed = datetime.strptime(new_date, DATE_FORMAT)
                    e["date"] = parsed.strftime(DATE_FORMAT)
                except ValueError:
                    print("❌ Invalid date format. Keeping old value.")

            save_expenses(expenses)
            print("✅ Expense updated successfully.")
            return

    print("❌ No expense found with that ID.")


def show_chart(expenses):
    """
    BONUS: Displays a bar chart and pie chart of spending by category
    using matplotlib. Falls back gracefully if matplotlib isn't installed.
    """
    if not expenses:
        print("\nNo expenses recorded yet. Add some first!\n")
        return

    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\n⚠️  matplotlib is not installed. Run: pip install matplotlib\n")
        return

    totals = {}
    for e in expenses:
        totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]

    categories = list(totals.keys())
    amounts = list(totals.values())

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Bar chart
    axes[0].bar(categories, amounts, color="#4C72B0")
    axes[0].set_title("Spending by Category")
    axes[0].set_xlabel("Category")
    axes[0].set_ylabel("Amount (₹)")
    axes[0].tick_params(axis="x", rotation=30)

    # Pie chart
    axes[1].pie(amounts, labels=categories, autopct="%1.1f%%", startangle=90)
    axes[1].set_title("Spending Distribution")

    plt.tight_layout()
    plt.show()
    print("📊 Chart displayed (close the chart window to return to the menu).")


# --------------------------------------------------------------
# MAIN MENU / PROGRAM LOOP
# --------------------------------------------------------------
def print_main_menu():
    print("\n" + "=" * 40)
    print("   💵  PERSONAL EXPENSE TRACKER  💵")
    print("=" * 40)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Summary")
    print("4. Edit Expense")
    print("5. Delete Expense")
    print("6. Show Chart (bonus)")
    print("7. Exit")
    print("=" * 40)


def main():
    """Main program loop. Loads existing data, then shows the menu."""
    expenses = load_expenses()

    print("Welcome to your Personal Expense Tracker!")
    if expenses:
        print(f"📂 Loaded {len(expenses)} previous expense record(s) from file.")
        # Requirement: display previous expense records at startup
        view_all_expenses(expenses)
    else:
        print("📂 No previous records found. Starting fresh.")

    while True:
        print_main_menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_all_expenses(expenses)
        elif choice == "3":
            view_summary(expenses)
        elif choice == "4":
            edit_expense(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            show_chart(expenses)
        elif choice == "7":
            print("\n👋 Thank you for using Personal Expense Tracker. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select a number between 1 and 7.")


if __name__ == "__main__":
    main()
