from start.start import If_Start
from game.game import Game

start= If_Start()

while True:
    print("1-register")
    print("2-login")

    choice = input("choice: create user/pass | chech user/pass  ")

    if choice == "1":
        start.write()

    elif choice == "2":
        if start.chek():
            game = Game()
            game.play()
            break
        