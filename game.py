import random
import time

from player import Player
from draw import draw_d20, draw_d6, draw_d4

def print_dramatic_text(text: str, delay=0.07):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

if __name__ == '__main__':
    # create character by collecting user input (name + class)
    # print character sheet
    # specify roll that must be beat and enemy initiative by collecting user input
    # any buffs / debuffs?
    # any critical success / failure?
    
    print_dramatic_text('You feel a burning sensation, whatever is before you is burning and blindingly bright. It takes a moment for your vision to adjust, and for the burning to simmer down to a comfortable warmth.')
    print_dramatic_text('Before you is the Sun. A distance voice, warm and welcoming asks, "Weary traveler, who are you?"')
    name = input('Name: ')
    # assign roles to player, randomly assigned
    print_dramatic_text('"' + name +', come forward for your role."')
    print_dramatic_text('You go to take a step and notice there is no ground beneath your feet, yet, you remain upright and do not fall. You simply float forward.')
    input('Press Enter to accept your fate.')
    roles = ['Healer', 'Mage', 'Slayer', 'Solbearer', 'Shield', 'Archer']
    fate = random.randint(0, 5)
    if name == 'Axel':
        role = roles[5]
    else:
        role = roles[fate]
    print_dramatic_text('Fate has spoken, your role is ' + role + '.')
    print_dramatic_text('What are you?')
    species = input('Species: ')

    print_dramatic_text('So it is decided, ' + name + ' the ' + species + ' your role is ' + role + '.')
    print_dramatic_text('Before you, you see an empty sheet.')
    print_dramatic_text('"' + name + ', let\'s see what you have been blessed with..."')

    input('Press Enter for your strength stat.')
    roll = random.randint(1, 20)
    draw_d20(roll)
    strength = roll
    if role == 'Slayer':
        strength == 20
    elif role == 'Archer':
        strength == 19

    print('*******************')
    print(name)
    print(species)
    print(role)
    print('Strength: ')
    print(strength)
    # works but if there is a way to print it next to each other do so
    # create a new player!
    player_one = Player(name, role, species)

    """print('Your name is ' + name + ' and your role is ' + role + '.')"""
    

    """player_one.take_damage(33)
    player_one.take_damage(66)
    player_one.take_damage(11)"""

    # space scene, before a sun
    # the sun is the narrator or something, asks for the player's name
    # the sun prompts the player to receive their destined role
    # prints the name and the role
    # roles are mage, healer, manipulator, ...
    # stats are health, strength, intellegence, luck, charm
    # luck dictates if you live or die in major battles, just a boost
    # three trial runs
    # Three encounters
    # roll die to get stats, roll die to determine attack
    # stats determine how you can fight
    # luck based on how much damage you do based on your stats
    # if you have 18-20 in luck you automatically get another dice role to help
    # in the final battle in the finishing blow you get a chance to roll two die, the higher role gets taken to determine if you win or not

    input('Press Enter to roll a d6.')
    roll = random.randint(1, 6)
    draw_d6(roll)
