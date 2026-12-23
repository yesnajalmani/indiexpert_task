from pythontask.dashboard.signup.signup import students, teachers
from pythontask.dashboard.login.login import login



def menu():
    while True:
        print("========================")
        print("-----registration-----")
        print("========================")
        print("1. Student registration")
        print("2. Teachers registration")
        print("3. login")
        print("4. exit")

        
        choice = int(input("enter your choice : "))
       

        if choice == 1:
            ob = students()
            ob.reg()
        elif choice == 2:
            obj = teachers()
            obj.reg()
        elif choice == 3:
            login()
        elif choice == 4:
            print("----exit----")
            break
        else:
            print("invalid choice")


if __name__ == "__main__":
    menu()