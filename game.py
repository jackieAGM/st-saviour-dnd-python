import random
import time

from player import Player
from player import Monster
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
    input('Press Enter to accept your fate.')
    roles = ['Healer', 'Mage', 'Slayer', 'Solbearer', 'Shield', 'Archer']
    fate = random.randint(0, 5)
    role = roles[fate]

    print_dramatic_text('Fate has spoken, your role is ' + role + '.')
    print_dramatic_text('What are you?')
    species = input('Species: ')

    print_dramatic_text('So it is decided, ' + name + ' the ' + species + ' your role is ' + role + '.')
    print_dramatic_text('Before you, you see an empty sheet.')
    print_dramatic_text('"' + name + ', let\'s see what you have been blessed with..."')
    
    # create a new player!
    player_one = Player(name, role, species)

    input('Press Enter for your strength stat.')
    player_one_s = random.randint(5, 20)
    draw_d20(player_one_s)
    strength = str(player_one_s)

    input('Press Enter for your intelligence stat.')
    player_one_in = random.randint(5, 20)
    draw_d20(player_one_in)
    intelligence = str(player_one_in)

    input('Press Enter for your magic stat.')
    player_one_m = random.randint(1, 20)
    draw_d20(player_one_m)
    magic = str(player_one_m)

    input('Press Enter for your luck stat.')
    player_one_l = random.randint(1, 20)
    draw_d20(player_one_l)
    luck = str(player_one_l)
    if player_one_l <= 5:
        print_dramatic_text('Accept this gift.')
        add = random.randint(3, 4)
        draw_d4(add)
        new = player_one_l + add
        draw_d20(new)
        luck = str(new)

    input('Press Enter for your charm stat.')
    player_one_c = random.randint(1, 20)
    draw_d20(player_one_c)
    charm = str(player_one_c)

    input('Press Enter for your healing stat.')
    player_one_h = random.randint(1, 20)
    draw_d20(player_one_h)
    healing = str(player_one_h)

    print('***************************')
    print('Name: ' + name)
    print('Species: ' + species)
    print('Role: ' + role)
    print('Strength: ' + strength + '\nMagic: ' + magic + '\nLuck: ' + luck + '\nIntelligence: ' + intelligence + '\nCharm: ' + charm + '\nHealing: ' + healing)
    print('***************************')

    print_dramatic_text('“Go forth and use your blessings wisely."')
    print_dramatic_text('You find yourself feeling drowsy and falling into a sweet slumber.')
    print(' ')
    print('Welcome to USpace!')
    print('Some things will happen randomly, and they will happen because of your stats. \nGood luck!')
    print(' ')
    print_dramatic_text('You wake up in what seems like a nurse\'s office. Someone around your age stands off to the side, looking out the window.')
    print('Do you wish to speak to them?')
    choice = input('Type Yes to interact, No to remain silent, or Neither to do something else.')  
    if choice == 'Yes':
        print_dramatic_text('You say: "Hello, who are you? Where am I?"')
    elif choice == 'No':
        print_dramatic_text('You remain silent and instead take in your surroundings. The office is empty except for the two of you. There is no nurse in sight.')
        print_dramatic_text('You look out the same window as the stranger, and you notice that it is eerily dark outside.')
        player_one_in += 3
        intelligence = str(player_one_in)
    elif choice == 'Neither':
        print_dramatic_text('You roll off the bed and take some damage.')
        player_one.take_damage(2.5)
        print_dramatic_text('You get up before the person sees.')
    else:
        print('Yes, No, or Neither. Pick one.')

    print_dramatic_text('The person finally turns toward you. She excitedly walks over to you.')
    print_dramatic_text('"Hello! My name is Aurora, nice to meet you! \nYou must be the newbie! ' + name + ', right? \nYou simply nod. \n"Great!! Welcome aboard!')
    print_dramatic_text('Let\'s go, I\'ll tour you around!')
    print_dramatic_text('She gives you a grand tour of the place, which oddly enough remsembled a school. Aurora stops in front of a ceiling to floor window.')
    print_dramatic_text('After some time, she turns to you. "You didn\'t hear this from me, but there is no out to this place. Once you come here, you\'re here for good.')
    print_dramatic_text('She lets that settle. "Let me show you to your dorm."')
    print_dramatic_text('After some time, you both reach your new room.')
    print_dramatic_text('As she is about to leave, you suddenly think of something. Maybe you should assure yourself that you aren\'t dreaming...')
    print_dramatic_text('Do you A: Ask her to punch you to see if you\'re dreaming, or B: Accept your fate.')
    yikes = input('Type A to get punched. Type B to suffer silently.')
    if yikes == 'A':
        print('Aurora hits you right in the stomach.')
        player_one.take_damage(20)
        print_dramatic_text('"Are you alright? I hope I didn\'t hit you too hard..."')
        if player_one_h >= 10:
            player_one.heal(5)
        print_dramatic_text('Aurora leaves after apologizing three times.')
    elif yikes == 'B':
        print_dramatic_text('You accept your fate and let Aurora go.')
        if player_one_c > 5:
            player_one_c += 3
            charm = str(player_one_c)
    else:
        print('A or B.')

    print_dramatic_text('The night passes, and day comes. The illusion of it anyway, you figure you\'ll never be able to tell the difference all thanks to the endless darkness out the window.')
    if player_one_l >= 15:
        print_dramatic_text('You get out of bed without rolling off or tripping on air.')
    elif player_one_l >= 8:
        print('You roll off the bed.')
        player_one.take_damage(5)
    else:
        print('You trip as you get out of bed.')
        player_one.take_damage(15)

    print_dramatic_text('You get ready and leave. You see a crowd of people, so you follow them. They lead you to the cafeteria, where you eat breakfast.')
    print_dramatic_text('Then, the crowd moves again. You move with them and get led to the training grounds.')
    print_dramatic_text('You are ushered off into a lonesome corner and a screen pops up before you.')
    print_dramatic_text(' \n< Who do you wish to fight? > \n< There are three options: Rise, Fall, and Silent. >')
    print_dramatic_text('< Fair warning, Silent is the hardest to defeat. You will be at a severe disadvantage.>')
    
    monster_one = Monster(identity = 'Rise')
    monster_two = Monster(identity = 'Fall')
    monster_tres = Monster(identity = 'Silent')
    fight = input('Type 0 for Rise, 1 for Fall, and 2 for Silent.')
   
    if fight == '2':
        print_dramatic_text('Looks like you\'ve run out of luck.')
        player_one.take_damage(80)
        if player_one_h >= 18:
            player_one.heal(70)
        elif player_one_s >= 17:
            print_dramatic_text('You attack with all your might!')
            monster_tres.damage_to(80)
            print_dramatic_text('Nicely done! But it isn\'t enough.')
        else:
            last_chance = []
            rolluno = random.randint(0, 20)
            last_chance.append(rolluno)
            rolldos = random.randint(0, 20)
            last_chance.append(rolldos)
            destiny = 0
            i = 0
            while i < len(last_chance):
                if(last_chance[i] > destiny):
                    destiny = last_chance[i]
                    draw_d20(destiny)
                    if destiny >= 17:
                        print('The odds were in your favor!')
                        monster_tres.damage_to(100)
                    elif destiny >= 12:
                        print_dramatic_text('Almost, almost...')
                        monster_tres.damage_to(50)
                    elif player_one_l >= 15:
                        print_dramatic_text('At least you have luck!')
                        print('You dodge the attack and let Silent charge into nothing and stumble.')
                        monster_tres.damage_to(25)
                        print('As if on cue, a beam of light came from the sky and burned the monster that was yet to get up.')
                        monster_tres.damage_to(100)
                    elif player_one_m >= 10:
                        print('Good thing magic exists!')
                        monster_tres.damage_to(100)
                    else:
                        print_dramatic_text('It seems that things were never meant to go in your favor...')
                        print_dramatic_text('Before you could even plea for mercy, you were silenced.')
                        player_one.take_damage(100)




    # luck dictates if you live or die in major battles, just a boost
    # Three encounters
    # roll die to determine attack
    # stats determine how you can fight
    # luck based on how much damage you do based on your stats
    # if you have 18-20 in luck you automatically get another dice role to help
    # in the final battle in the finishing blow you get a chance to roll two die, the higher roll gets taken to determine if you win or not
    
    print_dramatic_text('Is this truly your destiny?')
    print_dramatic_text('Until next time,' + name)
    print('New Stats:')
    print('***************************')
    print('Name: ' + name)
    print('Species: ' + species)
    print('Role: ' + role)
    print('Strength: ' + strength + '\nMagic: ' + magic + '\nLuck: ' + luck + '\nIntelligence: ' + intelligence + '\nCharm: ' + charm + '\nHealing: ' + healing)
    print('***************************')


    input('Press Enter to roll a d6.')
    roll = random.randint(1, 6)
    draw_d6(roll)
