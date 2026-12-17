# Project: Expense Tracker - Installment 7
# Author: Paul Ulysses Macarilay
# Description: Shows the landing page and the Main Menu.
# Description: 1 adds an expense (item, amount, category), 2 lists all expenses,
# Description: 3 shows count, subtotal, tax, grand total and verdict, 4 exits.
# Description: Expenses are saved to expenses.csv and loaded back on the next run.
# Description: Inputs are cleaned and bad input never crashes the program.


def print_banner():
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    print("MAIN MENU")
    print("\t[1] Add Expense")
    print("\t[2] View All Expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Paul Ulysses Macarilay | Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    return subtotal * (tax_percent / 100)


def size_message(amount):
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."


def ask_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                parts = line.split(",")
                if len(parts) != 3:
                    continue
                try:
                    amount = float(parts[1])
                except ValueError:
                    continue
                expenses.append({"item": parts[0], "amount": amount, "category": parts[2]})
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            file.write(f"{expense['item']},{expense['amount']},{expense['category']}\n")


def add_expense(expenses):
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    expenses.append({"item": item, "amount": amount, "category": category})
    print(size_message(amount))
    save_expenses(expenses)


def show_expenses(expenses):
    if len(expenses) == 0:
        print("  No expenses yet.")
        return

    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']:.2f}")
        number += 1


def show_total(expenses, tax_percent, budget):
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax

    print(f"\tExpenses: \t{count}")
    print(f"\tSubtotal: \t${subtotal:.2f}")
    print(f"\tTax ({tax_percent}%): \t${tax:.2f}")
    print(f"\tGrand Total: \t${total:.2f}")

    if total > budget:
        print(f"\tOver budget by ${total - budget:.2f}!")
    elif total > (budget * 0.9):
        print(f"\tCareful: only ${budget - total:.2f} left.")
    else:
        print(f"\tWithin budget. ${budget - total:.2f} left.")


def main():
    print_banner()

    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!\n")

    while True:
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("\tPlease choose 1, 2, 3 or 4.")

main()