'''
Problem Statement 24 : Smart Banking Menu System
Objective:
Design a menu-driven banking application using while loop and match-case.
Requirements:
Show menu continuously until user selects Exit
Options:
Create Account
Deposit Money
Withdraw Money
Check Balance
Exit
Constraints:
Minimum balance: ₹1000
Withdrawal should not exceed balance
Validate invalid inputs
Expected Concepts:
while loop (continuous system)
match-case (menu handling)
variables/state management
'''



# SMART BANKING MENU SYSTEM
# 1. Initialize Variables
balance = 0
account_created = False
 
# 2. Main Program
while True:
    print("\n================================")
    print("       SMART BANKING SYSTEM")
    print("================================")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Exit")
    try:
        choice = int(input("\nEnter your choice: "))
        match choice:
            # 1. Create Account
            case 1:
                if account_created == True:
                    print("Account already exists!")
                else:
                    balance = 1000
                    account_created = True
                    print("Account created successfully!")
                    print("Minimum balance of Rs.1000 added.")
            # 2. Deposit Money
            case 2:
                if account_created == False:
                    print("Please create an account first!")
                else:
                    amount = float(input("Enter deposit amount: "))
                    if amount > 0:
                        balance = balance + amount
                        print("Money deposited successfully!")
                        print("Current Balance:", balance)
                    else:
                        print("Enter an amount greater than zero!")
            # 3. Withdraw Money
            case 3:
                if account_created == False:
                    print("Please create an account first!")
                else:
                    amount = float(input("Enter withdrawal amount: "))
                    if amount <= 0:
                        print("Enter an amount greater than zero!")
                    elif balance - amount >= 1000:
                        balance = balance - amount
                        print("Money withdrawn successfully!")
                        print("Current Balance:", balance)
                    else:
                        print("Insufficient balance!")
                        print("Minimum balance of Rs.1000 must be maintained.")
            # 4. Check Balance
            case 4:
                if account_created == False:
                    print("Please create an account first!")
                else:
                    print("Your Current Balance is:", balance)
            # 5. Exit
            case 5:
                print("Thank you for using Smart Banking System!")
                break
            # Invalid Choice
            case _:
                print("Invalid choice! Please enter between 1 and 5.")
    except ValueError:
        print("Invalid input! Please enter numbers only.")
 