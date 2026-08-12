# ==========================================
#          EXPENSE TRACKER
#          DecodeLabs - Project 2
# ==========================================

# Initialize the total expense as 0
total = 0.0

# Display the project title and instructions
print("===== EXPENSE TRACKER =====")
print("Enter your expenses one by one.")
print("Enter 0 to finish.\n")

# Continuously ask the user to enter expenses
while True:

    # Try to get a valid number from the user
    try:
        expense = float(input("Enter expense amount: ₹"))

        # Check whether the entered expense is negative
        if expense < 0:
            print("Please enter a positive amount.\n")
            continue

        # If the user enters 0, stop the program
        if expense == 0:
            break

        # Add the new expense to the total
        total = total + expense

        # Display the newly added expense
        print(f"Expense added: ₹{expense:.2f}")

        # Display the current total expense
        print(f"Current total: ₹{total:.2f}\n")

    # Handle invalid input such as letters or symbols
    except ValueError:
        print("Invalid input! Please enter a valid number.\n")


# Display the final total after the user finishes entering expenses
print("==========================")
print(f"Total Spent: ₹{total:.2f}")
print("==========================")