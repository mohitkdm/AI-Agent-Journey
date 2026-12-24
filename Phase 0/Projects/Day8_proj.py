#  Bank Management System


class Bank:
    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited successfully!")
            print("Current Balance:", self.balance)
        else:
            print("Invalid deposit amount!")

    # Withdraw money
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount!")
        elif amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn successfully!")
            print("Remaining Balance:", self.balance)
        else:
            print("Insufficient Balance!")

    # Check balance
    def check_balance(self):
        print("Your Current Balance:", self.balance)

    # Display account details
    def display_account(self):
        print("\n------ Account Details ------")
        print("Account Holder:", self.name)
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)
        print("-----------------------------")


# Main program
account = None

while True:
    print("\n====== BANK MANAGEMENT SYSTEM ======")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Display Account")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        if account is None:
            name = input("Enter Account Holder Name: ")
            account_number = input("Enter Account Number: ")

            if name.strip() != "" and account_number.strip() != "":
                account = Bank(name, account_number)
                print("Account Created Successfully!")
            else:
                print("Name and Account Number cannot be empty!")
        else:
            print("Account already exists!")

    elif choice == "2":
        if account is not None:
            amount = float(input("Enter Deposit Amount: "))
            account.deposit(amount)
        else:
            print("Please Create an Account First!")

    elif choice == "3":
        if account is not None:
            amount = float(input("Enter Withdrawal Amount: "))
            account.withdraw(amount)
        else:
            print("Please Create an Account First!")

    elif choice == "4":
        if account is not None:
            account.check_balance()
        else:
            print("Please Create an Account First!")

    elif choice == "5":
        if account is not None:
            account.display_account()
        else:
            print("Please Create an Account First!")

    elif choice == "6":
        print("Thank You for Using Our Bank 💐💐!")
        break

    else:
        print("Invalid Choice! Please Try Again.")
