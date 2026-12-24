#  Class Method 
'''

class Bank:
    bname='PNB'
    bloc='Hodal'
    bmanager='Nikhil'
    bIFSC_Code='PUNB020400'

    @classmethod
    def bank_info(cls):
        print(f"Name : {cls.bname}")
        print(f"Location : {cls.bloc}")
        print(f"Manager : {cls.bmanager}")
        print(f"IFSC Code : {cls.bIFSC_Code}")
    
    @classmethod
    def change_loc(cls,new):
        cls.bloc=new
        print("Loaction Updated",new)
    
    def __init__(self,name,account,address,balance):
        self.name=name
        self.account=account
        self.address=address
        self.balance=balance
    

cus1=Bank("Mohit",2040017,"Hodal",20000)
cus2=Bank("Nikhil",2040016,"Hathin",25000)
cus3=Bank("Yash",2040015,"Palwal",30000)

print(cus1.name,cus2.name,cus3.name)
# print(Bank.bname,Bank.bloc,Bank.bmanager,Bank.bIFSC_Code)
# Bank.change_loc("HR")
Bank.bank_info()
'''

# Instacnce Method
'''
class bank:
    bname='SBI'
    location='Noida'
    IFSC='SBIN001101'

    def __init__(self,name,addr,account,bal):
        self.name=name
        self.addr=addr
        self.account=account
        self.bal=bal

    def customer_info(self):
        print(f"Name : {self.name}")
        print(f"Address : {self.addr}")
        print(f"Acccount : {self.account}")
        print(f"Balance : {self.bal}")

    def change_customer_add(self):
        new=input("Enter the new Address :- ")
        self.addr=new
        print("Address is change successfully")

    def deposit_amount(self):
        print("--- Deposite ---")
        amount=int(input("Enter Amount for Deposite.."))
        if amount<=0:
            print("Invalid Amount ! ")
        else:
            self.bal=self.bal+amount
            print("Depsoite Succesfully ....")
            print("Current Balance : ",self.bal)
    
    def withdraw_amount(self):
        print("--- withdraw ---")
        amount=int(input("Enter Amount For Withdraw .... "))
        if amount>self.bal:
            print("Insufficient Balance ! ")
        elif amount<=0:
            print("Invalid Amount...")
        else:
            self.bal=self.bal-amount
            print("Withdraw Successfully ... ")
            print("Current Balance : ",self.bal)

c1=bank("mohit","Hodal",204001,102030)
c2=bank("nikhil","palwal",204002,202030)
c3=bank("yash","banchari",204003,302030)

c1.customer_info()
c1.change_customer_add()
c1.customer_info()
'''

# Static Method

class bank:

    @staticmethod
    def calculate_int(amount,rate):
        interset=amount*rate/100
        return interset
    
    @staticmethod
    def check_amount(amount):
        if amount>0:
            return "Valid Amount"
        else:
            return "Invalid Amount"
        
print(bank.calculate_int(1000,5))
print(bank.check_amount(-150))
print(bank.check_amount(+150))
print(bank.check_amount(150))