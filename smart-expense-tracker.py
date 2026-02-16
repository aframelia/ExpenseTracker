import json

expenses = []

def add_expense():
    name = input("Expense name: ")
    amount = float(input("Amount: "))
    category = input("Category: ")

    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print("✅ Expense added!")

def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['name']} - £{expense['amount']} ({expense['category']})")

def calculate_total():
    total = sum(expense["amount"] for expense in expenses)
    print(f"💰 Total spent: £{total}")

def save_to_file():
    with open("expenses.json", "w") as f:
        json.dump(expenses, f)

def load_from_file():
    global expenses
    try:
        with open("expenses.json", "r") as f:
            expenses = json.load(f)
    except FileNotFoundError:
        expenses = []

def main():
    load_from_file()

    while True:
        print("\n1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            calculate_total()
        elif choice == "4":
            save_to_file()
            print("Goodbye 👋")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
