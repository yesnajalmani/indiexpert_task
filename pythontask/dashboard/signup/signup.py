from abc import ABC,abstractmethod
import json
import uuid
import datetime
import os
path=r"C:\Users\hp\OneDrive\Pictures\Desktop\python_task\indiexpert_task\indiexpert_task\dashboard\json\dashboard.json"
path1=os.path.join(path)



try:
    with open("dashboard/json/dashboard.json", "r") as file:
        data = json.load(file)

except FileNotFoundError:
    data = []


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
                with open(path1, "a") as file:
                    file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid name - {self.name}\n")
                print("invalid name")

        
        self.uuid = int(uuid.uuid4().hex[:4],16)
        
        while True:
            self.age=input("enter your age : ")
            if len(self.age)>0 and self.age.isdigit():
                break        
            else:
                with open(path1, "a") as file:
                    file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid age - {self.age}\n")
                print("not exist age")            
        
        while True:
            self.email=input("enter your email : ")
            if "@"  in self.email and  self.email.endswith(".com"):
                break
            else:
                with open(path1, "a") as file:
                    file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid email - {self.email}\n")
                print("invalid amail")         
        while True:
            self.password=input("enter your password : ")
            if len(self.password)>=4 and self.password.isdigit():
                break
            else:
                with open(path1, "a") as file:
                    file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid password - {self.password}\n")
                print("incorrect password , please try again")       
        

        print("----registration---")  

                
        self.signup_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
        now = datetime.datetime.now()
        print(now)
        
      
                
        user = {
            "name": self.name,
            "uuid": self.uuid,
            "age": self.age,
            "email": self.email,
            "password": self.password,
            "signup_time": self.signup_time,
            "role":"student"
        }
        data.append(user)
        user=[]
        with open(path1, "w") as file:
            json.dump(data, file, indent=4)

        
        print("students successfully registration ")




class teachers(reg):
    def reg(self):
        print("----start teachers registration---")
        while True:
            self.name=input("enter your name : ")
            if len(self.name)>=3 and self.name.isalpha():
                break
            else:
                with open(path1, "a") as file:
                    file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid name - {self.name}\n")
                print("invalid name")

        
        self.uuid = int(uuid.uuid4().hex[:4],16)
        
        while True:
            self.age=input("enter your age : ")
            if len(self.age)>0 and self.age.isdigit():
                break        
            else:
                with open(path1, "a") as file:
                    file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid age - {self.age}\n")
                print("not exist age")            
        
        while True:
            self.email=input("enter your email : ")
            if "@"  in self.email and  self.email.endswith(".com"):
                break
            else:
                with open(path1, "a") as file:
                    file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid email - {self.email}\n")
                print("invalid amail")         
        while True:
            self.password=input("enter your password : ")
            if len(self.password)>=4 and self.password.isdigit():
                break
            else:
                with open(path1, "a") as file:
                    file.write(f"[{datetime.datetime.now()}] [ERROR] - invalid password - {self.password}\n")
                print("incorrect password , please try again")       
        


        print("----registration---")
        self.signup_time = datetime.datetime.now().strftime("%d-%m-%Y %I:%M:%S %p")
        
        print(self.signup_time)
        
                
        user = {
            "name": self.name,
            "uuid": self.uuid,
            "age": self.age,
            "email": self.email,
            "password": self.password,
            "signup_time": self.signup_time,
            "role":"teacher"
            
        }
        data.append(user)
        user=[]
            
        with open (path1,"w") as file:
            
            json.dump(data,file,indent=4)

        print("teachers successfully registration ")





