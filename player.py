# step 1: define your class
import random

class Player:
    # step 2: define data members and types
    # name: str, role: str, health: int, strength: int, armor: float, luck: int, is_alive: bool
    # step 3: define our __init__()
    def __init__(self, name: str, role: str, species: str):
        self.name = name
        self.species = species
        self.role = role
        self.health = 100
        self.edurance  = 30.0
        if {self.role} == 'Shield':
            self.endurance == 50.0
        self.is_alive =  True

        # player stats
        self.strength = 0
        self.magic = 0
        self.luck = 0
        self.charm = 0
        self.healing = 0
        self.generate_stats()

    def generate_stats(self):
        self.strength = random.randint(1, 20)
        if {self.role} == 'Slayer':
            self.strength == 20
        elif {self.role} == 'Archer':
            self.strength == 19
        """print('Strength: ' f'{self.strength}')"""
        self.intelligence = random.randint(1, 20)
        self.magic = random.randint(1, 20)
        if {self.role} == 'Mage':
            self.magic == 20
        self.luck = random.randint(1, 20)
        if {self.role} == 'Solbearer':
            {self.luck} == 20
        elif {self.species} == 'Human':
            {self.luck} == 1
        self.charm = random.randint(1, 20)
        if{self.species} == 'Fox':
            {self.charm} == 20
        self.healing = random.randint(1, 20)
        if {self.role} == 'Healer':
            self.healing == 20
    # additional 4-sided die roll to add to a stat lower than or equal to 15

    def take_damage(self, damage: int):
        self.health -= damage
        if self.health <= 0:
            self.is_alive = False
            print (f'{self.name} the {self.role} took fatal damage!')
        else:
            print (f'{self.name} the {self.role} took {damage} damage!')
