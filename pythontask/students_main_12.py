<<<<<<< HEAD
from students.signup.signup import signup
from students.login.login import login
from students.search.search import search



def menu():
    while True:
        try:        
        
            print("======== menu =========")
            print("1. signup")
            print("2. login")
            print("3. search")
            print("4. exit")
            choice=int(input("enter your choice :"))           
            if choice==1:
                signup()    
            elif choice==2:
                login()
            elif choice==3:
                search()
            elif choice==4:
                print("exit")  
                break
            else:
                print("Invalid choice! Please enter 1 to 4")   

    # except ValueError:
    #     print("please enter a valid number")

        except Exception as menu:
            print("error",menu)
menu()        
=======
from students.signup.signup import signup
from students.login.login import login
from students.search.search import search



def menu():
    while True:
        try:        
        
            print("======== menu =========")
            print("1. signup")
            print("2. login")
            print("3. search")
            print("4. exit")
            choice=int(input("enter your choice :"))           
            if choice==1:
                signup()    
            elif choice==2:
                login()
            elif choice==3:
                search()
            elif choice==4:
                print("exit")  
                break
            else:
                print("Invalid choice! Please enter 1 to 4")   

    # except ValueError:
    #     print("please enter a valid number")

        except Exception as menu:
            print("error",menu)
menu()        
>>>>>>> 37e30ee63fe77202850dde6b16ed176329210324
