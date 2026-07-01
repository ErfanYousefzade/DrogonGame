import random
import math


class Player:
    def __init__(self):
        self.x = random.randint(0, 9)
        self.y = random.randint(0, 9)


class Dragon:
    def __init__(self):
        self.x = random.randint(0, 9)
        self.y = random.randint(0, 9)


class Game:
    def __init__(self):
        self.size = 10

        self.player = Player()

        while True:
            self.door_x = random.randint(0, 9)
            self.door_y = random.randint(0, 9)

            if self.door_x != self.player.x or self.door_y != self.player.y:
                break

        while True:
            self.dragon = Dragon()

            if (
                (self.dragon.x != self.player.x or self.dragon.y != self.player.y)
                and
                (self.dragon.x != self.door_x or self.dragon.y != self.door_y)
            ):
                break

    def distance(self):
        x = (self.player.x - self.dragon.x) ** 2
        y = (self.player.y - self.dragon.y) ** 2

        return math.sqrt(x + y)

    def move_player(self, move):

        if move == "w":
            if self.player.x > 0:
                self.player.x -= 1

        elif move == "s":
            if self.player.x < 9:
                self.player.x += 1

        elif move == "a":
            if self.player.y > 0:
                self.player.y -= 1

        elif move == "d":
            if self.player.y < 9:
                self.player.y += 1

    def move_dragon(self):

        d = self.distance()

        chance = 0

        if d < 1:
            chance = 90

        elif d < 2:
            chance = 30

        pointer_number = random.randint(1, 100)

        if pointer_number <= chance:

            if self.dragon.x < self.player.x:
                self.dragon.x += 1

            elif self.dragon.x > self.player.x:
                self.dragon.x -= 1

            elif self.dragon.y < self.player.y:
                self.dragon.y += 1

            elif self.dragon.y > self.player.y:
                self.dragon.y -= 1

    def show_map(self):

        d = self.distance()

        for i in range(self.size):

            for j in range(self.size):

                if i == self.player.x and j == self.player.y:
                    print("P", end=" ")



                elif d < 2 and i == self.dragon.x and j == self.dragon.y:
                    print("E", end=" ")

                else:
                    print("*", end=" ")

            print()

    def play(self):

        while True:

            self.show_map()

            move = input("whats your order (w a s d : ) ? ")

            self.move_player(move)

            self.move_dragon()

            if self.player.x == self.door_x and self.player.y == self.door_y:
                print("you win")
                break

            if self.player.x == self.dragon.x and self.player.y == self.dragon.y:
                print("you lose")
                break
            
if __name__=="__main__":
    lit=Game()
    lit.play()

    