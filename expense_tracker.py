import csv
import os
from datetime import date

FILENAME = "expenses.csv"


def load_expenses():
    """Read all expenses from the CSV file into a list of dictionaries."""
    expenses = []
    if os.path.exists(FILENAME):
        with open(FILENAME, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append(row)
    return expenses


def save_expense(expense):
    """Append a single expense to the CSV file."""
    file_exists = os.path.exists(FILENAME)
    with open(FILENAME, mode="a", newline="") as file:
        fieldnames = ["date", "amount", "category", "description"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow(expense)


def add_expense():
    """Ask the user for expense details and save them."""
    amount = input("Amount spent (KES): ")
    category = input("Category (e.g. food, transport, rent): ")
    description = input("Description: ")

    expense = {
        "date": str(date.today()),
        "amount": amount,
        "category": category,
        "description": description,
    }

    save_expense(expense)
    print("Expense added successfully!\n")


def view_expenses():
    """Display all stored expenses."""
    expenses = load_expenses()

    if not expenses:
        print("No expenses recorded yet.\n")
        return

    print("\n--- All Expenses ---")
    for expense in expenses:
        print(f"{expense['date']} | {expense['category']} | KES {expense['amount']} | {expense['description']}")
    print()


def main():
    while True:
        print("=== Expense Tracker ===")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Exit")

        choice = input("Choose an option (1-3): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")


if __name__ == "__main__":
    main()