# Project: Expense Tracker - Installment 5
# Author: Paul Ulysses Macarilay
# Description: Shows the landing page, Shows the Main Menu, 1 for each expenses you're adding, 2 for viewing all expenses(but noy yet avaialble), 
# Description: 3 for showing expenses, subtotal, Tax, Grand Total, and Verdict, and 4 for exiting.

print("=" * 40)
print("\t\tEXPENSE TRACKER")
print("\tKnow where your money goes.")
print("=" * 40)

name = input("What's your name? ")
tax_percent = float(input("Tax rate %? "))
budget = float(input("Your budget? "))
print(f"Welcome, {name}!\n")

count = 0
subtotal = 0

while True:
    print("MAIN MENU")
    print("\t[1] Add Expense")  
    print("\t[2] View All Expenses(coming soon)")
    print("\t[3] Show total spent")
    print("\t[4] Exit")

    choice = input("Choose 1-4: ")
    
    if choice == "1":
        amount = float(input("Amount? "))
        
        if amount > 200:
            print("  Huge expense - are you sure?")
        elif amount > 100:
            print("  Big expense.")
        elif amount > 50:
            print("  Moderate expense.")
        else:
            print("  Small expense.")
            
        count += 1
        subtotal += amount

    elif choice == "2":
        print("\tComing soon: the tracker can't remember each item yet.")

    elif choice == "3":
        tax = subtotal * (tax_percent / 100)
        total = subtotal + tax
        
        print(f"\tExpenses: \t{count}")
        print(f"\tSubtotal: \t${subtotal:.2f}")
        print(f"\tTax ({tax_percent}%): \t${tax:.2f}")
        print(f"\tGrand Total: \t${total:.2f}")
        
        over_budget = total > budget
        
        if over_budget:
            print(f"\tOver budget by ${total - budget:.2f}!")
        elif total > (budget * 0.9):
            left = budget - total
            print(f"\tCareful: only ${left:.2f} left.")
        else:
            left = budget - total
            print(f"\tWithin budget. ${left:.2f} left.")

    elif choice == "4":
        print(f"Goodbye, {name}!")
        print("-" * 40)
        print("Made by: Paul Ulysses Macarilay | Installment 5")
        print("=" * 40)
        break
    
    else:
        print("\tPlease choose 1, 2, 3 or 4.")