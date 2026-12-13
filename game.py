import random
import time
import sys
# importing classes from player.py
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
    print_dramatic_text('"' + name +', come forward for your role."')
    input('Press Enter to accept your fate.')
    # assigns roles to player, randomly assigned
    roles = ['Healer', 'Mage', 'Slayer', 'Solbearer', 'Shield', 'Archer']
    fate = random.randint(0, 5)
    role = roles[fate]

    #collects user input for customization and stores it in the variable
    print_dramatic_text('"Fate has spoken, your role is ' + role + '."')
    print_dramatic_text('"What are you?"')
    species = input('Species: ')

    print_dramatic_text('"So it is decided, ' + name + ' the ' + species + ' your role is ' + role + '."')
    print_dramatic_text('Before you, you see an empty sheet.')
    print_dramatic_text('"' + name + ', let\'s see the hand you are given..."')
    
    # create a new player!
    player_one = Player(name, role, species)

    #generates random stats for the player
    input('Press Enter for your strength stat.')
    player_one_s = random.randint(5, 20)
    draw_d20(player_one_s)
    #makes the int a str to make printing easier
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
    # since luck is very important in this game, if stat is too low, additional roll is given
    if player_one_l <= 7:
        print_dramatic_text('"Accept this gift."')
        add = random.randint(1, 4)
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

    # prints character sheet
    print('***************************')
    print('Name: ' + name)
    print('Species: ' + species)
    print('Role: ' + role)
    print('Strength: ' + strength + '\nMagic: ' + magic + '\nLuck: ' + luck + '\nIntelligence: ' + intelligence + '\nCharm: ' + charm + '\nHealing: ' + healing)
    print('***************************')

    print_dramatic_text('“Go forth and use your blessings wisely."')
    print_dramatic_text('You find yourself feeling drowsy and falling into a sweet slumber.')
    print('................................................')
    print('Welcome to USpace!')
    print('In this game, stats will determine how much you get out of random unlucky events.')
    print('Through certain choices, you have a chance to gain some stat points. \nYou will get an updated character sheet if you make it out.')
    print('Things will happen randomly, so make sure to always expect something. \nGood luck!')
    print('................................................')
    print_dramatic_text('You wake up in what seems like a nurse\'s office. Someone around your age stands off to the side, looking away from you.')
    print('Do you wish to speak to them?')
    # guidance to players if their stat is high enough
    if player_one_in >= 10:
        print_dramatic_text('***I wouldn\'t choose Neither if I were you...')
    choice = input('Type Yes to interact, No to remain silent, or Neither to do something else.')  
    if choice == 'Yes':
        print_dramatic_text('You say: "Hello, who are you? Where am I?"')
        player_one_c += 3
        charm = str(player_one_c)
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
        player_one.take_damage(200)
        if player_one.health <= 0:
            print('Game Over!')
            sys.exit()

    print_dramatic_text('The person finally turns toward you. She excitedly walks over to you.')
    print_dramatic_text('"Hello! My name is Aurora, nice to meet you!" \n"You must be the newbie! ' + name + ', right?" \nYou simply nod. \n"Great!! Welcome aboard!"')
    print_dramatic_text('"Let\'s go, I\'ll tour you around!"')
    print_dramatic_text('She gives you a grand tour of the place, which oddly enough remsembled a school. She soon stops in front of a ceiling to floor window.')
    print_dramatic_text('Turning to you, she says, "You didn\'t hear this from me, but there is no out of this place. Once you come here, you\'re here for good."')
    print_dramatic_text('She didn\'t give the thought enough time to settle. \n"Let me show you to your dorm."')
    print_dramatic_text('After some time, you both reach your new room.')
    print_dramatic_text('As she is about to leave, you think of something. Maybe you should make sure that you aren\'t dreaming...')
    print_dramatic_text('Do you A: Ask her to punch you to see if you\'re dreaming, or B: Accept your fate.')
    if player_one_in >= 15:
            print_dramatic_text('***Choice A gives you more magic, at a cost.')
    yikes = input('Type A to get punched. Type B to suffer silently.')
    if yikes == 'A':
        print('Aurora hits you right in the stomach.')
        print_dramatic_text('Definitely real...')
        player_one.take_damage(20)
        player_one_m += 4
        magic = str(player_one_m)
        print_dramatic_text('"Are you alright? I hope I didn\'t hit you too hard..."')
        if player_one_h >= 10:
            player_one.heal(10)
        print_dramatic_text('Aurora leaves after apologizing three times.')
    elif yikes == 'B':
        print_dramatic_text('You accept your fate and let Aurora go.')
        # depending on whether the player has 10 or less charm, the player gets an additional 3 points of it
        if player_one_c <= 10:
            player_one_c += 3
            charm = str(player_one_c)
    else:
        player_one.take_damage(200)
        if player_one.health <= 0:
            print('Game Over!')
            sys.exit()

    print_dramatic_text('The night passes, and day comes. The illusion of it anyway, you figure you\'ll never be able to tell the difference all thanks to the endless darkness outside.')
    if player_one_in >= 1:
            print_dramatic_text('***Heads up! You better hope your luck stat is high!!')
    if player_one_l >= 15:
        print_dramatic_text('You get out of bed without rolling off or tripping on air.')
    elif player_one_l >= 8:
        print('You roll off the bed. Mildly unlucky.')
        player_one.take_damage(5)
    else:
        print('You trip as you get out of bed. Horribly unlucky...')
        player_one.take_damage(15)

    print_dramatic_text('You get ready and leave. You see a crowd of people, so you follow them. They lead you to the cafeteria, where you eat breakfast.')
    player_one.heal(10)
    print_dramatic_text('Then, the crowd moves again. You move with them and get led to the training grounds.')
    print_dramatic_text('You are ushered off into a lonesome corner and a screen pops up before you.')
    print_dramatic_text(' \n< Who do you wish to fight? > \n< There are three options: Rise, Fall, and Silent. >')
    print_dramatic_text('< Fair warning, Silent is the hardest to defeat if you don\'t have a high magic stat. You will be at a severe disadvantage if your stats are generally low.>')
    # player chooses their battle
    # three monsters and they all have the same stats
    monster_one = Monster(identity = 'Rise')
    monster_tres = Monster(identity = 'Silent')
    fight = input('Type 1 for Rise, 2 for Silent')
    if fight == '1':
        print_dramatic_text('You\'ve got this!')
        if player_one_l <= 10:
            print_dramatic_text('You feel the odds turning in your favor.')
            player_one_l += 5
            luck = str(player_one_l)
            print('Your Luck is now: ' + luck)
        if player_one_m <= 10:
            print_dramatic_text('You feel power swell within you.')
            player_one_m += 5
            magic = str(player_one_m)
            print('Your Magic is now: ' + magic)
        if player_one_s <= 10:
            print_dramatic_text('You feel the odds turning in your favor.')
            player_one_s += 5
            luck = str(player_one_s)
            print('Your Strength is now: ' + strength)
        print_dramatic_text('The monster rises. It charges at you as soon as it sees you.')
        if player_one_s >= 9:
            print_dramatic_text('You attack with all your might!')
            monster_tres.damage_to(80)
            print_dramatic_text('Nicely done!')
        elif player_one_s >= 15:
            print_dramatic_text('You attack with all your might!')
            monster_tres.damage_to(120)
            print_dramatic_text('Wonderful!')
        elif player_one_l >= 9:
            print_dramatic_text('At least you have luck!')
            print('You dodge the attack and let Silent charge into nothing and stumble.')
            monster_tres.damage_to(25)
            print('As if on cue, a beam of light came from the sky and burned the monster that was yet to get up.')
            monster_tres.damage_to(120)
        elif player_one_m >= 10:
            print('Good thing magic exists!')
            monster_tres.damage_to(130)
        elif player_one_c >= 5:
                    print('You somehow charm the monster enough to stop it from moving...')
                    print('As it stands, you hit it!')
                    monster_tres.damage_to(100)
        else:
            print_dramatic_text('Yikes! The monster lands an attack on you!')
            player_one.take_damage(50)
   
    elif fight == '2':
        print_dramatic_text('Good luck. \nYou better hope your stats are high enough to help you...')
        player_one.take_damage(80)
        if player_one_h >= 18:
            print_dramatic_text('You heal yourself to ensure your survival.')
            player_one.heal(70)
        elif player_one_s >= 17:
            print_dramatic_text('You attack with all your might!')
            monster_tres.damage_to(80)
            print_dramatic_text('Nicely done! But it isn\'t enough.')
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
            # rolls two 20-sided die, the higher of the two gets taken
            last_chance = []
            rolluno = random.randint(0, 20)
            last_chance.append(rolluno)
            rolldos = random.randint(0, 20)
            last_chance.append(rolldos)
            here = 0
            i = 0
            while i < len(last_chance):
                if last_chance[i] > here:
                    here = last_chance[i]
                else:
                    i += 1
                input('Were the odds in your favor? (Press Enter)')
                draw_d20(here)
                # the greater the roll, the higher the chance of survival
                if here >= 17:
                    print('The odds were in your favor!')
                    monster_tres.damage_to(100)
                elif here >= 12:
                    print_dramatic_text('Almost, almost...')
                    monster_tres.damage_to(50)
                else:
                    print_dramatic_text('It seems that things were never meant to go in your favor...')
                    print_dramatic_text('Before you could even beg for mercy, you were silenced.')
                    player_one.take_damage(100)
    else:
        player_one.take_damage(200)
        if player_one.health <= 0:
            print('Game Over!')
            sys.exit()
    # using sys.exit(), the game will end automatically if the player has no health left
    if player_one.health <= 0:
        print('Game Over!')
        sys.exit()
    # continues the battle if player still isn't dead
    input(' ')
    print_dramatic_text('It seemed as if the monster was not going to move. Then a swift hit came your way.')
    print('Would you like to use one of your stats?')
    pick = input('1: Intelligence, 2: Strength, 3: Magic, 4: Luck, If all are too low, leave it to chance (Enter)')
    if pick == '1':
        if player_one_in >= 15:
            print('You dodge and get out of the way before the hit connects.')
    elif pick == '2':
        if player_one_s >= 15:
            print('You haul yourself away from the monster and land a hit using your weapon.')
            monster_tres.damage_to(20)
    elif pick == '3':
        if player_one_m >= 15:
            print('Using the power within, you direct a burst of magic toward the monster before it could strike.')
            monster_tres.damage_to(40)
    elif pick == '4':
        if player_one_l >= 17:
            print('You dodge the attack and let the universe help you. \nA potent blast of damage goes toward the monster.')
            monster_tres.damage_to(20)
    else:
        chance = []
        one = random.randint(0, 20)
        chance.append(one)
        two = random.randint(0, 20)
        chance.append(two)
        hope = 0
        i = 0
        while i < len(chance):
            if chance[i] > hope:
                hope = chance[i]
            else:
                i += 1
        input('Were the odds in your favor? (Press Enter)')
        draw_d20(hope)
        if hope >= 17:
            print('The odds were in your favor!')
            monster_tres.damage_to(100)
        elif hope >= 12:
            print_dramatic_text('Almost, almost...')
            monster_tres.damage_to(50)
        else:
            print_dramatic_text('It seems that things were never meant to go in your favor...')
            print_dramatic_text('Before you could even beg for mercy, you were silenced.')
            player_one.take_damage(100)
    if player_one.health <= 0:
        print('Game Over!')
        sys.exit()
    elif monster_tres.health <= 0:
        print('You won!')
        input(' ')
    input(' ')

    print_dramatic_text('When you finish the battle, the world around you changes.')
    print_dramatic_text('You find you are once again in space.')
    
    print_dramatic_text('Is this truly your destiny?')
    print_dramatic_text('Until next time, ' + name)
    print('*New Stats*:')
    print('***************************')
    print('Name: ' + name)
    print('Species: ' + species)
    print('Role: ' + role)
    print('Strength: ' + strength + '\nMagic: ' + magic + '\nLuck: ' + luck + '\nIntelligence: ' + intelligence + '\nCharm: ' + charm + '\nHealing: ' + healing)
    print('***************************')

    # stats determine how you can fight
