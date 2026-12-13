# step 1: define your class
import random

class Player:
    # step 2: define data members and types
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
    # stats can later go over 20 because of choices in game
    def generate_stats(self):
        self.strength = random.randint(5, 20)
        self.intelligence = random.randint(5, 20)
        self.magic = random.randint(1, 20)
        self.luck = random.randint(1, 20)
        self.charm = random.randint(1, 20)
        self.healing = random.randint(1, 20)

    # allows the player to take damage from opponents, or whenever there is an instance they can get hurt
    def take_damage(self, damage: int):
        self.health -= damage
        # prints out damage taken by the player
        if self.health > 0:
            self.is_alive = True
            print(f'{self.name} the {self.role} took {damage} damage!')
        # prints out a statement when the player loses all health
        elif self.health <= 0:
            self.is_alive = False
            print(f'{self.name} the {self.role} took fatal damage!')
    # this function allows players to heal
    # during the game this is heavily reliant on the healing stat
    def heal(self, amount: int):
        # takes the player's current health and adds the amount healed
        self.health = self.health + amount
        # makes health a string
        number = str(self.health)
        print('Your health is now: ' + number)

class  Monster:
    # this class is for the enemies the player can encounter
    # these are the monster's attributes
    def __init__(self, identity: str):
        self.hp = 200.0
        self.alive = True
        self.identity = identity

    # this functions allows monsters to take damage
    def damage_to(self, damage: int):
        self.hp -= damage
        if self.hp <= 0:
            self.alive = False
            print (f'{self.identity} took fatal damage!')
            print (f'{self.identity} is defeated!')
        else:
            print (f'{self.identity} took {damage} damage!')
            