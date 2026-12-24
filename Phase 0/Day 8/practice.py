# Beginner

# Create a Student class.
'''
class student:
    def __init__(self,name,rollno,course,age):
        self.name=name
        self.rollno=rollno
        self.course=course
        self.age=age
    
    def info(self):
        print("Student Info")
        print(f"Student Name :{self.name}\nStudent Roll NO :{self.rollno}\nStudent Course :{self.course}\nStudent Age :{self.age}")

s1=student("Mohit",21,"Btech",22)
s1.info()
'''

# Create a Car class.
'''
class car:
    def __init__(self,Cname,Cmodel,Cbrand):
        self.CarName=Cname
        self.CarMOdel=Cmodel
        self.CarBrand=Cbrand

    def car_info(self):
        print(f"\t Car Details \nCar Name:{self.CarName}\nCar Model:{self.CarMOdel}\nCar Brand :{self.CarBrand}")

c1=car("Baleno",2018,"Maruti")
c2=car("Areis",2026,"Tata")

c1.car_info()
c2.car_info()
'''

# Create a Book class.
'''
class Book:
    def __init__(self,bname,bauthor,bprice):
        self.BookName=bname
        self.BookAuthor=bauthor
        self.BookPrice=bprice
    
    def book_info(self):
        print("-"*20)
        print(f"Book Name : {self.BookName}\nBook Author : {self.BookAuthor}\nBook Price : {self.BookPrice}$")

b1=Book("WildLife","Frahan",230)
b2=Book("RichDad","Wilson",485)

b1.book_info()
b2.book_info()
'''

# Create a Person class.
'''
class Person:
    def __init__(self,pname,padd,pcont):
        self.person_name=pname
        self.person_address=padd
        self.person_contact=pcont
    def person_info(self):
        print("-"*20)
        print(f"Person Name :{self.person_name}\nPerson Address :{self.person_address}\nPerson Contact :{self.person_contact}")

p1=Person("Mohit","Hodal",9865327410)
p2=Person("Nikhil","Palwal",9764310258)

p1.person_info()
p2.person_info()
'''

# Create an Employee class.
'''
class Employee:
    def __init__(self,ename,eid,econt):
        self.employee_name=ename
        self.employee_ID=eid
        self.employee_Contact=econt
    
    def employee_info(self):
        print("-"*20)
        print(f"employee Name :{self.employee_name}\nemployee Id :{self.employee_ID}\nemployee Contact :{self.employee_Contact}")

e1=Employee("Mohit",102,9638527410)
e2=Employee("Nikhil",202,9638527411)

e1.employee_info()
e2.employee_info()
'''

# Create three objects from one class.
'''
class Student:
    def __init__(self, name, rollno):
        self.name = name
        self.rollno = rollno

    def display(self):
        print(self.name, self.rollno)


s1 = Student("Mohit", 21)
s2 = Student("Nikhil", 22)
s3 = Student("Rahul", 23)

s1.display()
s2.display()
s3.display()
'''

# Create a Rectangle class.
'''
class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def area(self):
        print("Area of rectangle is : ",self.length * self.width)
    
    def perimeter(self):
        print("Perimeter of Rectangle is : ",2*(self.length+self.width))
    
cal=Rectangle(length=int(input("Enter the length ")),width=int(input("Enter the width ")))
            
cal.area()
cal.perimeter()
'''

# Create a Circle class.
'''
class Circle:
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        print("Area of circle is : ",(22/7) * (self.radius**2))
    
    def perimeter(self):
        print("Perimeter of circle is : ",2*(22/7*self.radius))
    
cal=Circle(radius=int(input("Enter the radius ")))
            
cal.area()
cal.perimeter()
'''


#? Intermediate

# Create a BankAccount class with deposit and withdraw.
'''
class BankAccount:
    bname="PNB"
    bloc="Hodal"
    bifsc_code="PNB020400"

    def __init__(self,name,account,bal):
        self.customer_name=name
        self.customer_account_number=account
        self.customer_account_balance=bal
    def customer_info(self):
        print("-"*20)
        print(f"Customer Name :{self.customer_name}\nCustomer Account Number :{self.customer_account_number}\nCustomer Account Balance :{self.customer_account_balance}")
    
    def deposit(self):
        amount=int(input("Enter the Deposite Amount : "))
        if amount<=0:
            print("Invalid Amount !")
        else:
            self.customer_account_balance=self.customer_account_balance+amount
            print("Deposit Succesfully")
            self.customer_info()
    
    def withdraw(self):
        amount=int(input("Enter the Withdraw Amount : "))
        if amount>self.customer_account_balance:
            print("InSufficient Balance !")
        elif amount<=0:
            print("Invalid Amount !")
        else:
            self.customer_account_balance=self.customer_account_balance-amount
            print("Withdraw Successfully !")
            self.customer_info()

c1=BankAccount("Mohit","020400141414",12000)
c2=BankAccount("Nikhil","020400141415",12500)
c3=BankAccount("Yash","020400141416",13000)
c1.customer_info()
c2.customer_info()
c3.customer_info()
c1.deposit()
c1.withdraw()
'''

# Create a Student class with pass/fail method.
'''
class Student:
    def __init__(self,sname,scourse,sroll_no,smarks):
        self.student_name=sname
        self.student_course=scourse
        self.student_roll_no=sroll_no
        self.student_marks=smarks
    
    def student_info(self):
        print("-"*20)
        print(f"Student Name :{self.student_name}\nStudent Course :{self.student_course}\nStudent Roll No :{self.student_roll_no}\nStudent Marks :{self.student_marks}")

    def pass_fail(self):
        if self.student_marks>=35:
            print("Student Pass ")
        else:
            print("Student Fail !")
    
s1=Student("Mohit","Btech",1020585680,36)
s2=Student("Nikhil","12th",1020585675,96)
s3=Student("yash","10th",1020585685,76)
s4=Student("Tarun","M.A",1020585695,32)

s1.student_info()
s1.pass_fail()
s2.student_info()
s2.pass_fail()
s3.student_info()
s3.pass_fail()
s4.student_info()
s4.pass_fail()
'''

# Create an Employee class with salary calculation.
'''
class Employee:
    def __init__(self,ename,eid,ebasic_salery):
        self.employee_name=ename
        self.employee_id=eid
        self.employee_basic_salery=ebasic_salery

    def employee_info(self):
        print("-"*20)
        print(f"Employee Name :{self.employee_name}\nEmployee Id :{self.employee_id}\nEmployee Basic Salery :{self.employee_basic_salery}")

    def salery_calculation(self):
        da=(self.employee_basic_salery)*10/100
        hra=(self.employee_basic_salery)*20/100
        total_salery=(self.employee_basic_salery)+(da)+(hra)
        self.employee_info()
        print(f"Hra : {hra}\nDA : {da}\nTotal Salery : {total_salery}")
    
e1=Employee("Mohit",101,25500)
e2=Employee("Nikhil",102,27500)
e3=Employee("Yash",103,26500)

e1.salery_calculation()
e2.salery_calculation()
e3.salery_calculation()
'''

# Create a Product class with discount calculation.
'''
class Product:
    def __init__(self,pname,pid,pprice):
        self.product_name=pname
        self.product_id=pid
        self.product_price=pprice

    def product_info(self):
        print("-"*20)
        print(f"Product Name :{self.product_name}\nProduct Id :{self.product_id}\nProduct Price :{self.product_price}")

    def discount_calculation(self):
        discount=self.product_price*(float(input("Enter discount 10% to 40% Only : ")))/100
        total_amount=self.product_price-discount
        print(f"Product Price :{self.product_price}\nDiscount :{discount}\nTotal Amount :{total_amount}")
    
p1=Product("Mobile",101,25500)
p2=Product("Sampoo",102,500)
p3=Product("TV",103,57599)

p1.product_info()
p1.discount_calculation()
p2.product_info()
p2.discount_calculation()
p3.product_info()
p3.discount_calculation()
'''

# Create a LibraryBook class with issue/return methods.
'''
class BookLibrary:
    def __init__(self,bname,bauthor,bid,):
        self.book_name=bname
        self.book_author=bauthor
        self.book_id=bid
        self.book_status="Avialable"
    def book_info(self):
        print("-"*20)
        print(f"Book Name :{self.book_name}\nBook Author :{self.book_author}\nBook Id :{self.book_id}")
    def issue_book(self):
        if self.book_status=="Avialable":
            self.book_status="Issued"
            print("Book Issued Successfully! ")
        else:
            print("Book Already Issued!")
    def return_book(self):
        if self.book_status=="Issued":
            self.book_status="Avialable"
            print("Book Returned Successfully!")
        else:
            print("Book Already Available!")

b1 = BookLibrary("Python Basics", "John", 101)
b2 = BookLibrary("Java Programming", "James", 102)
b3 = BookLibrary("C Programming", "Dennis", 103)

b1.book_info()
b1.issue_book()
b1.book_info()
b1.return_book()
b1.book_info()
b2.book_info()
b2.issue_book()
b2.book_info()
b2.return_book()
b2.book_info()
b3.book_info()
b3.issue_book()
b3.book_info()
b3.return_book()
b3.book_info()
'''

# Create a ShoppingCart class.
'''
class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_product(self, pname, price):
        product = {
            "name": pname,
            "price": price
        }

        self.products.append(product)
        print(f"{pname} added to cart successfully!")

    def remove_product(self, pname):
        for product in self.products:
            if product["name"].lower() == pname.lower():
                self.products.remove(product)
                print(f"{pname} removed from cart!")
                return
        print("Product not found in cart!")

    def view_cart(self):
        if len(self.products) == 0:
            print("Your cart is empty!")
            return

        print("\n------ Shopping Cart ------")
        for product in self.products:
            print(f"Product: {product['name']}")
            print(f"Price: Rs. {product['price']}")
            print("-" * 25)

    def total_price(self):
        total = 0
        for product in self.products:
            total += product["price"]
        print(f"Total Price: Rs. {total}")

cart = ShoppingCart()

# Adding products
cart.add_product("Mobile", 20000)
cart.add_product("Laptop", 50000)
cart.add_product("Mouse", 500)

cart.view_cart()

cart.total_price()

cart.remove_product("Mouse")

cart.view_cart()
cart.total_price()
'''

# Create a Mobile class with price and discount.
'''
class Mobile:
    def __init__(self,mname,mbrand,mprice):
        self.mobile_name=mname
        self.mobile_brand=mbrand
        self.mobile_price=mprice
    
    def mobile_info(self):
        print("*"*20)
        print(f"Mobile Name : {self.mobile_name}\nMobile Brand :{self.mobile_brand}\nMobile Price :{self.mobile_price}")
    
    def cal_discount(self):
        discount_percent = float(input("Enter discount (10 to 40%): "))
        if discount_percent < 10 or discount_percent > 40:
            print("Invalid Discount! Please enter between 10 and 40.")
            return

        discount_amount = self.mobile_price * (discount_percent / 100)
        final_price = self.mobile_price - discount_amount

        print(f"Mobile Price : {self.mobile_price}")
        print(f"Discount : {discount_amount}")
        print(f"Final Price : {final_price}")

m1=Mobile("Poco M7 5g","Poco",13499)
m2=Mobile("Infinix Hot 11","Infinix",11499)
m3=Mobile("Realme C30","Realme",9599)

m1.mobile_info()
m1.cal_discount()
m2.mobile_info()
m2.cal_discount()
m3.mobile_info()
m3.cal_discount()
'''

# Create a Movie class with rating.
'''
class Movie:
    def __init__(self,mname,mdiretor,myear,mrating):
        self.movie_name=mname
        self.movie_direcctor=mdiretor
        self.movie_year=myear
        self.movie_rating=mrating
    def movie_info(self):
        print("-"*20)
        print(f"Movie Name :{self.movie_name}\nMovie Director :{self.movie_direcctor}\nMovie Year :{self.movie_year}\nMovie Rating :{self.movie_rating}")
    def check_rating(self):
        if 8<=self.movie_rating<=10:
            print("Excellent Movie ..")
        elif 6<=self.movie_rating<=8:
            print("Good Movie ..")
        elif 4<=self.movie_rating<=6:
            print("Average Movie ..")
        elif 0<self.movie_rating<=4:
            print("Bad Movie ..")
        else:
            print("No Rating !")
m1=Movie("King","Sidhart",2026,9.8)
m2=Movie("Doomsday","Wilson",2026,9.8)
m3=Movie("Himmatwala","Soye Raj",2023,3.5)

m1.movie_info()
m1.check_rating()
m2.movie_info()
m2.check_rating()
m3.movie_info()
m3.check_rating()
'''

# Create a Laptop class with specifications.
'''
class Laptop:
    def __init__(self, lname, brand, processor, ram, storage, price):
        self.laptop_name = lname
        self.laptop_brand = brand
        self.processor = processor
        self.ram = ram
        self.storage = storage
        self.price = price

    def laptop_info(self):
        print("\n" + "=" * 30)
        print(f"Laptop Name : {self.laptop_name}")
        print(f"Brand       : {self.laptop_brand}")
        print(f"Processor   : {self.processor}")
        print(f"RAM         : {self.ram}")
        print(f"Storage     : {self.storage}")
        print(f"Price       : Rs. {self.price}")
        print("=" * 30)

    def check_price(self):
        if self.price >= 80000:
            print("Premium Laptop")
        elif self.price >= 50000:
            print("Mid-Range Laptop")
        else:
            print("Budget Laptop")

l1 = Laptop("MacBook Air", "Apple", "M3", "16GB", "512GB SSD", 110000)
l2 = Laptop("Inspiron 15", "Dell", "Intel i5", "8GB", "512GB SSD", 65000)
l3 = Laptop("IdeaPad Slim 3", "Lenovo", "Ryzen 5", "8GB", "512GB SSD", 42000)

l1.laptop_info()
l1.check_price()

l2.laptop_info()
l2.check_price()

l3.laptop_info()
l3.check_price()
'''

# Create a Contact class.
'''
class Contact:
    def __init__(self, name, phone, email):
        self.contact_name = name
        self.phone_number = phone
        self.email = email

    def contact_info(self):
        print("\n" + "=" * 25)
        print(f"Name  : {self.contact_name}")
        print(f"Phone : {self.phone_number}")
        print(f"Email : {self.email}")
        print("=" * 25)

    def update_phone(self, new_phone):
        self.phone_number = new_phone
        print("Phone number updated successfully!")

    def update_email(self, new_email):
        self.email = new_email
        print("Email updated successfully!")

c1 = Contact("Mohit", "9876543210", "mohit@gmail.com")
c2 = Contact("Rahul", "9876543211", "rahul@gmail.com")
c3 = Contact("Aman", "9876543212", "aman@gmail.com")

c1.contact_info()
c2.contact_info()
c3.contact_info()

c1.update_phone("9999999999")
c1.update_email("newmohit@gmail.com")

c1.contact_info()
'''
