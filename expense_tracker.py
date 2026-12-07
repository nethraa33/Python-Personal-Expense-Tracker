
import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

# Add a new expense
def add_expense():
    print("\n--- ADD NEW EXPENSE ---")

    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Please use YYYY-MM-DD.")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid amount!")
        return

    description = input("Enter description: ").strip()

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(FILE_NAME) == 0:
            writer.writerow(["Date", "Category", "Amount", "Description"])

        writer.writerow([date, category, amount, description])

    print("Expense added successfully!")


# View all expenses
def view_expenses():
    print("\n--- ALL EXPENSES ---")

    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        expenses = list(reader)

        if not expenses:
            print("No expenses recorded yet.")
            return

        for expense in expenses:
            print(
                f"Date: {expense['Date']} | "
                f"Category: {expense['Category']} | "
                f"Amount: Rs.{expense['Amount']} | "
                f"Description: {expense['Description']}"
            )


# Filter expenses by category
def filter_expenses():
    print("\n--- FILTER EXPENSES ---")

    category = input("Enter category to filter: ").strip().lower()

    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        found = False

        for expense in reader:
            if expense["Category"].strip().lower() == category:
                print(
                    f"Date: {expense['Date']} | "
                    f"Amount: Rs.{expense['Amount']} | "
                    f"Description: {expense['Description']}"
                )
                found = True

        if not found:
            print("No expenses found in this category.")


# Show total expenses per category
def category_summary():
    print("\n--- CATEGORY SUMMARY ---")

    if not os.path.exists(FILE_NAME):
        print("No expenses found.")
        return

    totals = {}

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for expense in reader:
            category = expense["Category"]
            amount = float(expense["Amount"])

            totals[category] = totals.get(category, 0) + amount

    if not totals:
        print("No expenses recorded yet.")
        return

    for category, total in totals.items():
        print(f"{category}: Rs.{total:.2f}")


# Main menu
def main():
    while True:
        print("\n====================================")
        print("       PERSONAL EXPENSE TRACKER")
        print("====================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses by Category")
        print("4. Category-wise Expense Summary")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            print("Thank you for using Personal Expense Tracker!")
            break
        else:
            print("Invalid choice! Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
