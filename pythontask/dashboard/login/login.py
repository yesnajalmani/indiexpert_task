import json
def login():
    email=input("enter your email : ")
    password=input("enter your password : ") 
    try:
        with open("dashboard/json/dashboard.json","r") as file:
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
