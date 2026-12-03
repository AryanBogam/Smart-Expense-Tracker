expenses = []

def add_expense():
    print("\n===== ADD NEW EXPENSE =====")

    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    date = input("Enter date (DD-MM-YYYY): ")

    expense = {
        "name": name,
        "amount": amount,
        "date": date
    }

    expenses.append(expense)

    print("\nExpense added successfully!")


def view_expenses():
    print("\n===== ALL EXPENSES =====")

    if len(expenses) == 0:
        print("No expenses found!")

    else:
        for i, expense in enumerate(expenses, start=1):
            print("\nExpense Number:", i)
            print("Name:", expense["name"])
            print("Amount: Rs.", expense["amount"])
            print("Date:", expense["date"])


def total_expenses():
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("\nTotal Expenses: Rs.", total)


def search_expense():
    search = input("\nEnter expense name to search: ")

    found = False

    for expense in expenses:
        if search.lower() in expense["name"].lower():

            print("\nExpense Found!")
            print("Name:", expense["name"])
            print("Amount:", expense["amount"])
            print("Date:", expense["date"])

            found = True

    if not found:
        print("Expense not found!")


def average_expense():
    if len(expenses) == 0:
        print("No expenses available!")

    else:
        total = 0

        for expense in expenses:
            total += expense["amount"]

        average = total / len(expenses)

        print("Average Expense: Rs.", average)


# MAIN PROGRAM

while True:

    print("\n================================")
    print("       PERSONAL EXPENSE TRACKER")
    print("================================")

    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Expenses")
    print("4. Search Expense")
    print("5. Average Expense")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        search_expense()

    elif choice == "5":
        average_expense()

    elif choice == "6":
        print("\nThank you for using Expense Tracker!")
        print("Have a great day!")
        break

    else:
        print("\nInvalid choice! Please try again.")
