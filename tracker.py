# Project: Expense Tracker - Installment 4
# Author: Paul Ulysses Macarilay
# Description: Shows the landing page, asks for two expenses with size messages, tax rate and budget, then prints a summary and budget verdict.

print("=" * 40)
print("\t\tEXPENSE TRACKER")
print("\tKnow where your money goes.")
print("=" * 40)

print("\nMAIN MENU")
print("\t[1] Add Expense\t\t(coming soon)")
print("\t[2] View All Expenses\t(coming soon)")
print("\t[3] Show total spent\t(coming soon)")
print("\t[4] Exit\t\t(coming soon)\n")

name = input("What's your name? ")
print(f"Welcome, {name}! Let's log two expenses.")

subtotal = 0

item1 = input("First expense? ")
amount1 = float(input("Amount? "))
if amount1 > 200:
    print("  Huge expense - are you sure?")
elif amount1 > 100:
    print("  Big expense.")
elif amount1 > 50:
    print("  Moderate expense.")
else:
    print("  Small expense.")
subtotal += amount1

item2 = input("Second expense? ")
amount2 = float(input("Amount? "))
if amount2 > 200:
    print("  Huge expense - are you sure?")
elif amount2 > 100:
    print("  Big expense.")
elif amount2 > 50:
    print("  Moderate expense.")
else:
    print("  Small expense.")
subtotal += amount2

if amount1 > 100 and amount2 > 100:
    print("  Two big expenses in a row - slow down!")

tax_percent = float(input("Tax rate %? "))
budget = float(input("Your budget? "))

average = subtotal / 2
tax = subtotal * (tax_percent / 100)
total = subtotal + tax

print()
print("-" * 40)

print("SUMMARY")
print(f"\t-{item1} \t${amount1:.2f}")
print(f"\t-{item2} \t${amount2:.2f}")
print(f"Subtotal: \t\t${subtotal:.2f}")
print(f"Average: \t\t${average:.2f}")
print(f"Tax ({tax_percent}%): \t\t${tax:.2f}")
print(f"Grand Total: \t\t${total:.2f}")

over_budget = total > budget

if over_budget:
    print(f"Over budget by ${total - budget:.2f}!")
elif total > (budget * 0.9):
    left = budget - total
    print(f"Careful: only ${left:.2f} left.")
else:
    left = budget - total
    print(f"Within budget. ${left:.2f} left.")

print("Made by: Paul Ulysses Macarilay | Installment 4")
print("-" * 40)