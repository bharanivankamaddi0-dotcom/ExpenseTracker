print("====================================")
print("        EXPENSE TRACKER")
print("====================================")

total = 0

while True:
    expense = float(input("Enter expense amount: ₹"))
    total += expense

    choice = input("Do you want to add another expense? (yes/no): ")

    if choice.lower() != "yes":
        break

print("\n====================================")
print("Total Spent: ₹", total)
print("====================================")
print("Thank you for using Expense Tracker!")