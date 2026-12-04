
import json
from pathlib import Path
from datetime import datetime

# ==============================
# EXPENSE TRACKER - VERSION 2.0
# ==============================

FILE_NAME = Path("expenses.json")


# Load expenses from JSON file
def load_expenses():
    if FILE_NAME.exists():
        try:
            with FILE_NAME.open("r", encoding="utf-8") as file:
                return json.load(file)
        except json.JSONDecodeError:
            print("Warning: Expense file is corrupted.")
            return []
    return []


expenses = load_expenses()


# Save expenses to JSON file
def save_expenses():
    with FILE_NAME.open("w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


# Generate next expense ID
def generate_id():
    return max(
        (expense["id"] for expense in expenses),
        default=0
    ) + 1


# Add Expense
def add_expense():

    print("\n===== ADD EXPENSE =====")

    name = input("Enter Expense Name: ").strip()

    if not name:
        print("Expense name cannot be empty!")
        return

    try:
        amount = float(input("Enter Amount (₹): "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    expense = {
        "id": generate_id(),
        "name": name,
        "amount": amount,
        "date": datetime.now().strftime("%d-%m-%Y")
    }

    expenses.append(expense)
    save_expenses()

    print("Expense Added Successfully!")


# View All Expenses
def view_expenses():

    print("\n========== ALL EXPENSES ==========")

    if not expenses:
        print("No Expenses Found!")
        return

    print(f"{'ID':<5}{'NAME':<20}{'AMOUNT':<15}{'DATE'}")
    print("-" * 55)

    for expense in expenses:
        print(
            f"{expense['id']:<5}"
            f"{expense['name']:<20}"
            f"₹{expense['amount']:<14.2f}"
            f"{expense['date']}"
        )


# Search Expense
def search_expense():

    print("\n===== SEARCH EXPENSE =====")

    search_name = input("Enter Expense Name: ").strip().lower()

    if not search_name:
        print("Please enter a search name!")
        return

    found = False

    for expense in expenses:

        if search_name in expense["name"].lower():

            print(
                f"ID: {expense['id']} | "
                f"Name: {expense['name']} | "
                f"Amount: ₹{expense['amount']:.2f} | "
                f"Date: {expense['date']}"
            )

            found = True

    if not found:
        print("Expense Not Found!")


# Delete Expense
def delete_expense():

    print("\n===== DELETE EXPENSE =====")

    try:
        expense_id = int(input("Enter Expense ID: "))
    except ValueError:
        print("Please enter a valid ID!")
        return

    for expense in expenses:

        if expense["id"] == expense_id:

            confirm = input(
                f"Delete {expense['name']} (₹{expense['amount']:.2f})? (y/n): "
            ).lower()

            if confirm == "y":
                expenses.remove(expense)
                save_expenses()
                print("Expense Deleted Successfully!")
            else:
                print("Deletion Cancelled!")

            return

    print("Expense ID Not Found!")


# Calculate Total Expenses
def total_expenses():

    print("\n===== EXPENSE SUMMARY =====")

    total = sum(expense["amount"] for expense in expenses)

    print(f"Total Transactions: {len(expenses)}")
    print(f"Total Expenses: ₹{total:.2f}")


# Main Menu
def main():

    while True:

        print("\n" + "=" * 35)
        print("       PERSONAL EXPENSE TRACKER")
        print("=" * 35)

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expense")
        print("4. Delete Expense")
        print("5. Calculate Total")
        print("6. Exit")

        choice = input("\nEnter Your Choice: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            search_expense()

        elif choice == "4":
            delete_expense()

        elif choice == "5":
            total_expenses()

        elif choice == "6":
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("Invalid Choice! Please Try Again.")


if __name__ == "__main__":
    main()
