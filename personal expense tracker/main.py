import json
import os
from datetime import datetime

FILE_NAME = "expenses.json"

# Load existing expenses
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        expenses = json.load(file)
else:
    expenses = []


def save_expenses():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


def add_expense():
    print("\n===== Add New Expense =====")

    title = input("Enter expense title: ")
    category = input("Enter category (Food/Travel/Study/etc): ")

    try:
        amount = float(input("Enter amount: ₹"))
    except:
        print("Invalid amount entered.")
        return

    date = datetime.now().strftime("%d-%m-%Y %H:%M")

    expense = {
        "title": title,
        "category": category,
        "amount": amount,
        "date": date
    }

    expenses.append(expense)
    save_expenses()

    print("Expense added successfully.\n")


def view_expenses():
    print("\n===== Expense History =====")

    if len(expenses) == 0:
        print("No expenses found.\n")
        return

    total = 0

    for i, expense in enumerate(expenses, start=1):
        print(f"""
{i}. {expense['title']}
   Category : {expense['category']}
   Amount   : ₹{expense['amount']}
   Date     : {expense['date']}
""")

        total += expense["amount"]

    print(f"Total Expenses: ₹{total}\n")


def category_summary():
    print("\n===== Category Summary =====")

    summary = {}

    for expense in expenses:
        category = expense["category"]

        if category in summary:
            summary[category] += expense["amount"]
        else:
            summary[category] = expense["amount"]

    for category, amount in summary.items():
        print(f"{category} : ₹{amount}")

    print()


def highest_expense():
    print("\n===== Highest Expense =====")

    if len(expenses) == 0:
        print("No expenses available.\n")
        return

    highest = expenses[0]

    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense

    print(f"""
Title    : {highest['title']}
Category : {highest['category']}
Amount   : ₹{highest['amount']}
Date     : {highest['date']}
""")


while True:
    print("========== PERSONAL EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Category Summary")
    print("4. Highest Expense")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        category_summary()

    elif choice == "4":
        highest_expense()

    elif choice == "5":
        print("Program closed.")
        break

    else:
        print("Invalid choice. Try again.\n")