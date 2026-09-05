expenseslist = []

print("Welcome to Expense Tracker")

while True:
    print("=== MENU ===")
    print("Press 1. Add expenses")
    print("Press 2. View all expenses")
    print("Press 3. View total expenses")
    print("Press 4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        date = input("Enter the date: ")
        category = input("Enter the category (Food/Travel/Makeup): ")
        description = input("Enter more details: ")
        amount = float(input("Enter amount: "))

        expenses = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenseslist.append(expenses)

        print("DONE. Expenses added successfully!")

    elif choice == 2:
        if len(expenseslist) == 0:
            print("No expenses added")
        else:
            print("=== Your Expenses Here ===")

            count = 1

            for eachexpenses in expenseslist:
                print(
                    f"Number {count}: "
                    f"{eachexpenses['date']}, "
                    f"{eachexpenses['category']}, "
                    f"{eachexpenses['description']}, "
                    f"₹{eachexpenses['amount']}"
                )

                count = count + 1

    elif choice == 3:
        total = 0

        for eachexpenses in expenseslist:
            total = total + eachexpenses["amount"]

        print(f"Total Expenses: ₹{total}")

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice, Try Again")