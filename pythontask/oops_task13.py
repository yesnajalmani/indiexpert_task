class student:
    def __init__(self):
        self.name=input("enter your name : ")
        self.age=int(input("enter your age : "))
        self.qualification=input("enter your qualification : ")

    def students(self):
        print(f"name : {self.name}")   
        print(f"age : {self.age}")
        print(f"qualification : {self.qualification}")
ob=student()
ob.students()
