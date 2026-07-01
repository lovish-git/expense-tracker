
import os

expenses = []

# Load saved expenses
if os.path.exists("expenses.txt"):
    file = open("expenses.txt", "r")
    for line in file:
        expenses.append(float(line.strip()))
    file.close()

while True:
    print("\n========== EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Show Total Expense")
    print("5. Exit")
    print("=====================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter expense amount: "))
        expenses.append(amount)

        file = open("expenses.txt", "w")
        for expense in expenses:
            file.write(str(expense) + "\n")
        file.close()

        print("Expense Added Successfully!")

    elif choice == "2":
        if len(expenses) == 0:
            print("No Expenses Found.")
        else:
            print("\nExpenses:")
            for i, expense in enumerate(expenses, start=1):
                print(f"{i}. ₹{expense}")

    elif choice == "3":
        if len(expenses) == 0:
            print("No Expenses to Delete.")
        else:
            for i, expense in enumerate(expenses, start=1):
                print(f"{i}. ₹{expense}")

            num = int(input("Enter expense number to delete: "))

            if 1 <= num <= len(expenses):
                expenses.pop(num - 1)

                file = open("expenses.txt", "w")
                for expense in expenses:
                    file.write(str(expense) + "\n")
                file.close()

                print("Expense Deleted Successfully!")
            else:
                print("Invalid Choice!")

    elif choice == "4":
        total = sum(expenses)
        print(f"Total Expense = ₹{total}")

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")