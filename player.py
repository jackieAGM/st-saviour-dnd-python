# step 1: define your class
import random
import sys

class Player:
    # step 2: define data members and types
    # name: str, role: str, health: int, strength: int, armor: float, luck: int, is_alive: bool
    # step 3: define our __init__()
    def __init__(self, name: str, role: str, species: str):
        self.name = name
        self.species = species
        self.role = role
        self.health = 100.0
        self.is_alive =  True
        # player stats
        self.strength = 0
        self.magic = 0
        self.luck = 0
        self.charm = 0
        self.healing = 0
        self.generate_stats()

    # using random.randint to generate a random stat number
    def generate_stats(self):
        self.strength = random.randint(5, 20)
        self.intelligence = random.randint(5, 20)
        self.magic = random.randint(1, 20)
        self.luck = random.randint(1, 20)
        self.charm = random.randint(1, 20)
        self.healing = random.randint(1, 20)

    def take_damage(self, damage: int):
        self.health -= damage
        if self.health > 0.0:
            self.is_alive = True
            print(f'{self.name} the {self.role} took {damage} damage!')
        elif self.health <= 0.0:
            self.is_alive = False
            print(f'{self.name} the {self.role} took fatal damage!')
            print('Game Over!')
            sys.exit()


    def heal(self, amount: int):
        self.health = self.health + amount
        number = str(self.health)
        print('Your health is now: ' + number)
                
class  Monster:
    def __init__(self, identity: str):
        self.hp = 200.0
        self.alive = True
        self.identity = identity

    def damage_to(self, damage: int):
        self.hp -= damage
        if self.hp <= 0:
            self.alive = False
            print (f'{self.identity} took fatal damage!')
            print (f'{self.identity} is defeated!')
        else:
            print (f'{self.identity} took {damage} damage!')