# Banking Information System using Python

import datetime

accounts = {}

# Create New Account
def create_account():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        print("Account already exists!")
        return

    name = input("Enter Customer Name: ")
    mobile = input("Enter Mobile Number: ")
    amount = float(input("Enter Initial Deposit Amount: "))

    accounts[acc_no] = {
        "name": name,
        "mobile": mobile,
        "balance": amount,
        "transactions": [
            f"{datetime.datetime.now()} - Account Created - Deposit ₹{amount}"
        ]
    }

    print("Account created successfully!")


# Deposit Money
def deposit_money():
    acc_no = input("Enter Account Number: ")

    if acc_no not in accounts:
        print("Account not found!")
        return

    amount = float(input("Enter Deposit Amount: "))

    accounts[acc_no]["balance"] += amount

    accounts[acc_no]["transactions"].append(
        f"{datetime.datetime.now()} - Deposited ₹{amount}"
    )

    print("Money deposited successfully!")


# Withdraw Money
def withdraw_money():
    acc_no = input("Enter Account Number: ")

    if acc_no not in accounts:
        print("Account not found!")
        return

    amount = float(input("Enter Withdrawal Amount: "))

    if amount <= accounts[acc_no]["balance"]:

        accounts[acc_no]["balance"] -= amount

        accounts[acc_no]["transactions"].append(
            f"{datetime.datetime.now()} - Withdrawn ₹{amount}"
        )

        print("Withdrawal successful!")

    else:
        print("Insufficient balance!")


# Check Balance
def check_balance():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:
        print("\nCustomer Name:", accounts[acc_no]["name"])
        print("Mobile:", accounts[acc_no]["mobile"])
        print("Balance: ₹", accounts[acc_no]["balance"])

    else:
        print("Account not found!")


# Transaction History
def show_transactions():
    acc_no = input("Enter Account Number: ")

    if acc_no in accounts:

        print("\nTransaction History")

        for transaction in accounts[acc_no]["transactions"]:
            print(transaction)

    else:
        print("Account not found!")


# Main Program
while True:

    print("\n===== BANKING INFORMATION SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Balance Enquiry")
    print("5. Transaction History")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_account()

    elif choice == "2":
        deposit_money()

    elif choice == "3":
        withdraw_money()

    elif choice == "4":
        check_balance()

    elif choice == "5":
        show_transactions()

    elif choice == "6":
        print("Thank you for using Banking Information System")
        break

    else:
        print("Invalid choice!")