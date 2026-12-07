from tabulate import tabulate

print("===============================================")
print("       PERSONAL EXPENSE AND BUDGET TRACKER    ")
print("===============================================")

transaction = []
categories = set()
transaction_type = ("income", "expense")
max_digits = 18

while True:
    print("1.Add Income")
    print("2.Add Expense")
    print("3.View all Transactions")
    print("4.View Financial Summary")
    print("5.View Category-wise Spending")
    print("6.Search Transaction by Category")
    print("7.Exit")
    print("===============================================")

    choice = input("Enter your choice (1-7): ").strip()
    if choice not in ("1", "2", "3", "4", "5", "6", "7"):
        print("Invalid choice. Enter a number from 1 to 7.")
        continue
    choice = int(choice)

    match choice:
        case 1:
            print("============ Add Income ============")
            while True:
                amount = input("Enter Amount: Rs. ").strip()
                if len(amount) > max_digits:
                    print("Please enter an amount with 18 digits or fewer.")
                    continue
                if amount.isdecimal():
                    amount = int(amount)
                    if amount > 0:
                        break
                print("Enter a whole number greater than zero.")

            category = input("Enter Category: ").strip().title()
            while not category:
                category = input("Category cannot be blank. Enter Category: ").strip().title()

            discription = input("Enter Description: ")
            record = {
                "type": transaction_type[0],
                "amount": amount,
                "discription": discription,
                "category": category
            }
            transaction.append(record)
            categories.add(category)
            print("Income Added Successfully")
            input("\nPress Enter to return to the main menu...")

        case 2:
            print("============ Add Expense ============")
            while True:
                amount = input("Enter Amount: Rs. ").strip()
                if len(amount) > max_digits:
                    print("Please enter an amount with 18 digits or fewer.")
                    continue
                if amount.isdecimal():
                    amount = int(amount)
                    if amount > 0:
                        break
                print("Enter a whole number greater than zero.")

            category = input("Enter Category: ").strip().title()
            while not category:
                category = input("Category cannot be blank. Enter Category: ").strip().title()

            discription = input("Enter Description: ")
            record = {
                "type": transaction_type[1],
                "amount": amount,
                "discription": discription,
                "category": category
            }
            transaction.append(record)
            categories.add(category)
            print("Expense Added Successfully")
            input("\nPress Enter to return to the main menu...")

        case 3:
            print("\n========== All Transactions ==========")
            if transaction:
                print(tabulate(transaction, headers="keys", tablefmt="grid"))
            else:
                print("No transactions recorded yet.")
            input("\nPress Enter to return to the main menu...")

        case 4:
            print("============ Financial Summary ============")
            total_income = 0
            total_expense = 0
            for record in transaction:
                if record["type"] == "income":
                    total_income += record["amount"]
                elif record["type"] == "expense":
                    total_expense += record["amount"]

            balance = total_income - total_expense
            summary = [
                ["Total Income", total_income],
                ["Total Expense", total_expense],
                ["Available Balance", balance]
            ]
            print(tabulate(summary, headers=["Summary", "Amount (Rs.)"], tablefmt="grid"))
            input("\nPress Enter to return to the main menu...")

        case 5:
            print("=========== Category-Wise Spending ===========")
            category_spending = {}
            for record in transaction:
                if record["type"] == "expense":
                    category = record["category"]
                    amount = record["amount"]
                    if category in category_spending:
                        category_spending[category] += amount
                    else:
                        category_spending[category] = amount

            if category_spending:
                print(tabulate(category_spending.items(),
                               headers=["Category", "Total Spent (Rs.)"],
                               tablefmt="grid"))
            else:
                print("No expenses recorded yet.")
            input("\nPress Enter to return to the main menu...")

        case 6:
            print("========== Search Transaction by Category ==========")
            category_name = input("Enter Category Name: ").strip().title()
            if category_name in categories:
                for record in transaction:
                    if category_name == record["category"]:
                        amount = record["amount"]
                        print(category_name, "Rs.", amount)
            else:
                print("No transactions found for that category.")
            input("\nPress Enter to return to the main menu...")

        case 7:
            print("Thank you for your time.")
            break