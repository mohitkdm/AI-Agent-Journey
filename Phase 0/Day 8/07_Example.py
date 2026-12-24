class Bank:
    Bank_name="PNB"
    Bank_Loc="Hodal"
    Bank_IFSC="PNB020400"

    def __init__(self,name,account,balance):
        self.name=name
        self.account=account
        self.balance=balance

    def customer_info(self):
        print("="*20)
        print(f"Customer Name: {self.name}")
        print(f"Customer Account Number : {self.account}")
        print(f"Customer Balance :{self.balance}")
        print("-"*15)

    def deposite(self):
        Amount=int(input("Enter amount for deposite.. "))
        if Amount<=0:
            print("Enter Valid Amount !")
        else:
            self.balance+=Amount
            print("Deposite SuccessFully.....")
            print(f"Current Balance {self.balance}")
        
    
    def withdraw(self):
        Amount=int(input("Enter amount for withdraw ..... "))
        
        if Amount<=0:
            print("Invalid Amount")
        elif Amount>self.balance:
            print("Insufficent Balance ... ")
        else:
            self.balance-=Amount
            print("Withdraw Successfully .... ")
            print(f"Current Balance {self.balance}")
    
c1=Bank("Mohit",10204000,10500)
c2=Bank("Nikhil",10205000,11500)
c3=Bank("Yash",10206000,12500)

# c1.customer_info()
# c3.customer_info()
# c2.customer_info()
c1.deposite()
c2.withdraw()
