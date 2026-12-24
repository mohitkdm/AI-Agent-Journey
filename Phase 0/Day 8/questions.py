# Question 1
'''
class person:
    def __init__(self,name,age,city):
        self.name=name
        self.age=age
        self.city=city
    
    def info(self):
        print("-+"*10)
        print(f"Person Name :{self.name}")
        print(f"Person Age :{self.age}")
        print(f"Person City :{self.city}")
        print("-"*15)

p1=person("Mohit",21,"Hodal")
p2=person("Nikhil",18,"Banchari")
p3=person("Yash",16,"Palwal")

p1.info()
p3.info()
p2.info()
'''
# Question 2
'''
class student:
    def __init__(self,name,rollno,course,marks):
        self.name=name
        self.rollno=rollno
        self.course=course
        self.marks=marks
    
    def student_info(self):
        print("-"*20)
        print(f"Student Name: {self.name}")
        print(f"Student Roll NO: {self.rollno}")
        print(f"Student Course: {self.course}")
        print(f"Student Marks: {self.marks}")

stu1=student("Mohit",21,"Btech",860)
stu2=student("Nikhil",17,"12th",870)
stu3=student("Yash",16,"10th",880)

stu1.student_info()
'''

# Question 3 Rectangular
'''
class find:
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def area(self):
        print("Area of rectangle is : ",self.length * self.width)
    
    def perimeter(self):
        print("Perimeter of Rectangle is : ",2*(self.length+self.width))
    
cal=find(length=int(input("Enter the length ")),width=int(input("Enter the width ")))
            
cal.area()
cal.perimeter()
'''
