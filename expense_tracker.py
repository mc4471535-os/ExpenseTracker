import csv
import os

# List of expenses stored as dictionaries
expensesList = []

FILE_NAME = "expenses.csv"

# Create CSV file if it does not exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Description", "Amount"])

# Load previously saved expenses
with open(FILE_NAME, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        expense = {
            "date": row["Date"],
            "category": row["Category"],
            "description": row["Description"],
            "amount": float(row["Amount"])
            
        }

        expensesList.append(expense)


print("Welcome to Expense Tracker!")

while True:
    print("\n========== MENU ==========")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. Exit")

    choice = input("Please enter your choice: ")

    # 1. ADD EXPENSE
    if choice == "1":

        date = input("On which date did you make this expense? ")
        category = input(
            "What type of expense was it? (Food, Travel, Makeup, Books, other): "
        )
        description = input("Enter expense details: ")

        try:
            amount = float(input("Enter the amount: "))

            if amount <= 0:
                print("Please enter an amount greater than zero.")
                continue

        except ValueError:
            print("Invalid amount! Please enter a number.")
            continue

        # Store expense in a dictionary
        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expensesList.append(expense)

        # Save expense in CSV file
        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                expense["date"],
                expense["category"],
                expense["description"],
                expense["amount"]
            ])

        print("\nDone! Your expense has been added successfully.")

    # 2. VIEW ALL EXPENSES
    elif choice == "2":

        if len(expensesList) == 0:
            print("No expenses found. Please add an expense first.")

        else:
            print("\n========== ALL EXPENSES ==========")

            count = 1

            for eachExpense in expensesList:

                print(
                    f"Expense Number {count}: "
                    f"Date: {eachExpense['date']}, "
                    f"Category: {eachExpense['category']}, "
                    f"Description: {eachExpense['description']}, "
                    f"Amount: Rs. {eachExpense['amount']:.2f}"
                )

                count += 1

    # 3. VIEW TOTAL EXPENSES
    elif choice == "3":

        total = 0

        for eachExpense in expensesList:
            total = total + eachExpense["amount"]

        print(f"\nTOTAL EXPENSES = Rs. {total:.2f}")

    # 4. EXIT
    elif choice == "4":

        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
