import csv
from datetime import datetime

# File to store expenses
FILE_NAME = "expenses.csv"

# Create file if it doesn't exist
try:
    open(FILE_NAME, 'x').close()
    with open(FILE_NAME, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Amount", "Category", "Note"])
except FileExistsError:
    pass


def add_expense():
    """Add a new expense"""
    amount = input("Enter amount: ₹")
    category = input("Enter category (Food, Travel, Shopping, etc.): ")
    note = input("Enter note (optional): ")
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(FILE_NAME, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, amount, category, note])

    print("✅ Expense added successfully!\n")


def view_expenses():
    """View all expenses"""
    try:
        with open(FILE_NAME, 'r') as file:
            reader = csv.reader(file)
            next(reader)  # skip header
            expenses = list(reader)

        if not expenses:
            print("No expenses found.\n")
            return

        print("\n📜 All Expenses:")
        print("-" * 50)
        for expense in expenses:
            print(f"{expense[0]} | ₹{expense[1]} | {expense[2]} | {expense[3]}")
        print("-" * 50 + "\n")
    except FileNotFoundError:
        print("No expenses file found.\n")


def view_total():
    """View total spending"""
    total = 0
    with open(FILE_NAME, 'r') as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        for row in reader:
            total += float(row[1])

    print(f"💰 Total spent: ₹{total}\n")


def menu():
    """Main menu"""
    while True:
        print("==== EXPENSE TRACKER ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total Spending")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            view_total()
        elif choice == "4":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice! Please try again.\n")


if __name__ == "__main__":
    menu()
