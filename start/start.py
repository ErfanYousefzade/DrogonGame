class If_Start:
    @staticmethod
    def write():
        username = input("please enter your username? :  ")
        password = input("please enter your password? :  ")

        with open("username.txt", "w") as f:
            f.write(username)

        with open("password.txt", "w") as f:
            f.write(password)

        print("register successful")
    @staticmethod
    def chek():
        username = input("enter username: ")
        password = input(" enter password: ")

        with open("username.txt", "r") as f:
            username_main = f.read()

        with open("password.txt", "r") as f:
            pasword_main = f.read()

        if username == username_main and password == pasword_main:
            print("login is correct ")
            return True

        print("wrong")
        return False


if __name__=="__main__":
    start=If_Start()
    choice = input("enter your order: (write/chek)")

    if choice == "write":
        start.write()

    elif choice == "chek":
        start.chek()
    
    