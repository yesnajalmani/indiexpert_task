import json
import os
path=r"C:\Users\hp\OneDrive\Pictures\Desktop\python_task\indiexpert_task\indiexpert_task\dashboard\json\dashboard.json"
path1=os.path.join(path)
def login():
    email=input("enter your email : ")
    password=input("enter your password : ") 
    try:
        with open(path1,"r") as file:
            data=json.load(file)
        found=False
    
        for i in data:
            if i["email"]==email and i["password"]==password:
                print(i)
                print("-----login succesfull-----")
                found=True
                break
        if not found:
            print("invalid email or password:")
    except Exception as e:
        print("error",e)            
