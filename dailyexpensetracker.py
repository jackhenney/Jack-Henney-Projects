#Welcome message
print("Welcome to the Daily Expense Tracker!")
print()
print("Menu:")
print("1. Add a new expense")
print("2. View all expenses")
print("3. Calculate total and average expense")
print("4. Clear all expenses")
print("5. Exit")

choice = int(input("Please select(1-5): "))
expenses = []
while choice != 5:

    if choice == 1:
        new_expense_amount = float(input())
        expenses.append(new_expense_amount)
        print("Expense added successfully!")
    elif choice == 2:
        if expenses == []:
            print("No expenses recorded yet.")
        else:
            print("Your expenses:")
            for i, amount in enumerate(expenses, start=1):
                print(f"{i}. {amount:.2f}")
    elif choice == 3:
        if expenses == []:
            print("No expenses recorded yet.")
        else:
            #Declare total and average variables
            total = 0
            average = 0

            for amount in expenses:
                total += amount

            average = total / len(expenses)

            print(f"Total expense: {total:.2f}")
            print(f"Average expense: {average:.2f}")
    elif choice == 4:
        expenses.clear()
        print("All expenses cleared.")
    else:
        print("Invalid choice. Please try again.")

    choice = int(input("Please select(1-5): "))

print("Exiting the Daily Expense Tracker. Goodbye!")