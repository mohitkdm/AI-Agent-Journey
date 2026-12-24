class student:

    def __init__(self,name,rollno,course,age):
        self.name=name
        self.rollno=rollno
        self.course=course
        self.age=age

    def info(self):
        print("-"*20)
        print(f"Student Name : {self.name}")
        print(f"Student Roll No : {self.rollno}")
        print(f"Student Course : {self.course}")
        print(f"Student Age : {self.age}")
        print("-"*20)


s1=student("Mohit",24035004503,"Btech",22)
s2=student("Nikhil",2030568016,"12th",18)
s3=student("Yash",1020585680,"10th",16)

students=[s1,s2,s3]

while True:
    print("\n -_-_-_ Student Management System _-_-_-")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student ")
    print("4. Delete Student ")
    print("5. Exit ")

    choice=input("Enter Performing Task :  ")

    if choice=='1':
        name=input("Enter Your Name : ")
        rollno=int(input("Enter Your Roll no : "))
        age=int(input("Enter Your Age : "))
        course=input("Enter Your Course : ")

        s=student(name,rollno,age,course)
        students.append(s)
        print("Student added Successfully ..... ")
    
    elif choice=='2':
        if len(students)==0:
            print("No student Found ! ")
        else:
            for s in students:
                s.info()
    
    elif choice=='3':
        roll_no=int(input("Enter the roll no for search......... "))
        found=False
        for s in students:
            if s.rollno==roll_no:
                s.info()
                found=True
                break
        if not found:
            print("Student not Found ! ")

    elif choice=='4':
        roll_no=int(input("Enter the rollno for delete... "))
        for s in students:
            if s.rollno==roll_no:
                students.remove(s)
                print("Student remove successfully.... ")
                break
        else:
            print("Student not found ! ")
    
    elif choice=='5':
        print("Thank You🌹🌹")
        break
    
    else:
        print("Invalid Choice")