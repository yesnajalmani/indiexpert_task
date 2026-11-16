from abc import ABC,abstractmethod

import uuid


class reg(ABC):
    @abstractmethod
    def reg(self):
        pass


class students(reg):
    def reg(self):
        print("----start student registration---")
        while True:
            self.name=input("enter your name : ")
            if len(self.name)>=3 and self.name.isalpha():
                break
            else:
                print("invalid name")

        
        self.uuid = uuid.uuid4().hex[:4]
        
        while True:
            self.age=input("enter your age : ")
            if len(self.age)>0 and self.age.isdigit():
                break        
            else:
                print("not exist age")            
        
        while True:
            self.email=input("enter your email : ")
            if "@"  in self.email and  self.email.endswith(".com"):
                break
            else:
                print("invalid amail")         
        while True:
            self.password=input("enter your password : ")
            if len(self.password)>=4 and self.password.isdigit():
                break
            else:
                print("incorrect password , please try again")              

        print("students successfully registration ")


class teachers(reg):
    def reg(self):
        print("----start teachers registration---")
        while True:
            self.name=input("enter your name : ")
            if len(self.name)>=3 and self.name.isalpha():
                break
            else:
                print("invalid name")

        
        self.uuid = uuid.uuid4().hex[:4]
        
        while True:
            self.age=input("enter your age : ")
            if len(self.age)>0 and self.age.isdigit():
                break        
            else:
                print("not exist age")            
        
        while True:
            self.email=input("enter your email : ")
            if "@"  in self.email and  self.email.endswith(".com"):
                break
            else:
                print("invalid amail")         
        while True:
            self.password=input("enter your password : ")
            if len(self.password)>=4 and self.password.isdigit():
                break
            else:
                print("incorrect password , please try again")       
        



        print("----registration---")
        print("name : ",self.name)
        print("Student UUID:", self.uuid)
        print("age : ",self.age)
        print("email : ",self.email)
        print("password : ",self.password)

        print("teachers successfully registration ")

def menu():
    while True:

        print("-----registration-----")
        print("1. Student registration")
        print("2. Teachers registration")
        print("3. exit")

        choice=int(input("enter your choice : "))
        if choice==1:
            ob=students()
            ob.reg()
        elif choice==2:
            obj=teachers()
            obj.reg()
        elif choice==3:
            print("----exit----")
        else:
            print("invalid choice")
menu()
