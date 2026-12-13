import random
import time
import sys
# importing classes from player.py, this ensures that the functions work, an example is healing
from player import Player
from player import Monster
from draw import draw_d20, draw_d6, draw_d4

def print_dramatic_text(text: str, delay=0.05):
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
    # user input is accepted and stored in variable name, this is the name used for the character
    name = input('Name: ')
    print_dramatic_text('"' + name +', come forward for your role."')
    input('Press Enter to accept your fate.')
    # assigns roles to player, randomly assigned
    roles = ['Healer', 'Mage', 'Slayer', 'Solbearer', 'Shield', 'Archer']
    fate = random.randint(0, 5)
    role = roles[fate]

    # collects user input for customization and stores it in variable species
    print_dramatic_text('"Fate has spoken, your role is ' + role + '."')
    print_dramatic_text('"What are you?"')
    species = input('Species: ')

    # \' allows the text to be printed without the program confusing it for the end of a quote
    print_dramatic_text('"So it is decided, ' + name + ' the ' + species + ' your role is ' + role + '."')
    print_dramatic_text('Before you, you see an empty sheet.')
    print_dramatic_text('"' + name + ', let\'s see the hand you are given..."')
    
    # create a new player!
    player_one = Player(name, role, species)

    # generates random stats for the player
    input('Press Enter for your strength stat.')
    player_one_s = random.randint(5, 20)
    # shows the stat on a 20-sided die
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
    # gives the player more healing points if the player has ten luck points or lower
    if player_one_l <= 10:
            print_dramatic_text('"Accept this gift."')
            more = random.randint(1, 4)
            draw_d4(more)
            free = player_one_h + more
            draw_d20(free)
            healing = str(free)

    # prints character sheet
    # \n moves the text to a new line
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
    print('................................................\n ')
    print_dramatic_text('You wake up in what seems like a nurse\'s office. Someone around your age stands off to the side, looking away from you.')
    print('Do you wish to speak to them? \n')
    # hint to players if their stat is high enough
    # this form is used instead of the variable intelligence because intelligence is a str, player_one_in is an int
    if player_one_in >= 10:
        print_dramatic_text('***I wouldn\'t choose Neither if I were you...\n ')
    # using input and if statements, when this code is run, the player can make choices
    # the choices determine what the player is given
    choice = input('Type Yes to interact, No to remain silent, or Neither to do something else.')  
    if choice == 'Yes':
        print_dramatic_text('You say: "Hello, who are you? Where am I?"')
        # adds 3 points to the Charm stat, this is seen in other options
        player_one_c += 3
        charm = str(player_one_c)
        print_dramatic_text('Your Charm stat is now: ' + charm)
    elif choice == 'No':
        print_dramatic_text('You remain silent and instead take in your surroundings. The office is empty except for the two of you. There is no nurse in sight.')
        print_dramatic_text('You look out the same window as the stranger, and you notice that it is eerily dark outside.')
        player_one_in += 3
        intelligence = str(player_one_in)
        print_dramatic_text('Your Intelligence stat is now: ' + intelligence)
    elif choice == 'Neither':
        print_dramatic_text('You roll off the bed and take some damage.')
        # subtracts the number in () from player health
        player_one.take_damage(2.5)
        print_dramatic_text('You get up before the person sees.')
    else:
        #ends the game if the player doesn't pick one of the options
        # essentially sys.exit() is present to stop the code from running
        player_one.take_damage(200)
        if player_one.health <= 0:
            print('Game Over!')
            sys.exit()

    print_dramatic_text('The person turns toward you. She excitedly walks over to you.')
    print_dramatic_text('"Hey! My name is Aurora, nice to meet you!" \n"You must be the newbie! ' + name + ', right?" \nYou simply nod. \n"Great!! Welcome aboard!"')
    print_dramatic_text('"Let me give you a tour!"')
    print_dramatic_text('She gives you a grand tour, and the place oddly enough looks like a school. She comes to a stop in front of a ceiling to floor window.')
    print_dramatic_text('She says, "You didn\'t hear this from me, but there is no leaving this place. Once you\'re here, you\'re here for good."')
    print_dramatic_text('She didn\'t give the thought time to settle. \n"Let me show you to your dorm."')
    print_dramatic_text('You walk there in silence.')
    print_dramatic_text('As she is about to leave, you think of something. Maybe you should make sure that you aren\'t dreaming...')
    print_dramatic_text('Do you A: Ask her to punch you to see if you\'re dreaming, or B: Accept your fate.')
    # more guidance, but this time the intelligence stat has to be higher
    if player_one_in >= 15:
            print_dramatic_text('***Choice A gives you more magic, at a cost.')
    yikes = input('Type A to get punched. Type B to suffer silently.')
    if yikes == 'A':
        print('Aurora hits you right in the stomach.')
        print_dramatic_text('Definitely real...')
        player_one.take_damage(20)
        player_one_m += 4
        magic = str(player_one_m)
        print_dramatic_text('Your Magic stat is now: ' + magic)
        print_dramatic_text('"Are you alright? I hope I didn\'t hit you too hard..."')
        if player_one_h >= 10:
            # adds number in () to player health
            player_one.heal(10)
        print_dramatic_text('Aurora leaves after apologizing three times.')
    elif yikes == 'B':
        print_dramatic_text('You accept your fate and let Aurora go.')
        # depending on whether the player has 10 or less charm, the player gets an additional 3 points of it
        if player_one_l <= 10:
            player_one_l += 5
            luck = str(player_one_l)
            print_dramatic_text('Your Luck stat is now: ' + luck)
    #ends the game if the player doesn't pick one of the options
    else:
        player_one.take_damage(200)
        if player_one.health <= 0:
            print('Game Over!')
            sys.exit()

    print_dramatic_text('The night passes, and day comes. The illusion of it anyway, you figure you\'ll never be able to tell the difference all thanks to the endless darkness outside.')
    if player_one_in >= 1:
        print_dramatic_text('***Heads up! You better hope your luck stat is high!!')
    if player_one_l >= 19:
        print_dramatic_text('You get out of bed without rolling off or tripping on air.')
        print_dramatic_text('You feel strength rise in you.')
        player_one_s += 4
        strength = str(player_one_s)
    elif player_one_l >= 14:
        print_dramatic_text('You get out of bed without rolling off or tripping on air.')
    elif player_one_l >= 9:
        print('You roll off the bed. Unlucky...')
        player_one.take_damage(5)
    elif player_one_l >= 4:
        print('You roll off the bed. Mildly unlucky.')
        player_one.take_damage(10)
    else:
        print('You trip as you get out of bed. Horribly unlucky...')
        player_one.take_damage(15)

    print_dramatic_text('You get ready and leave. You see a crowd of people, so you follow them. They lead you to the cafeteria, where you eat breakfast.')
    player_one.heal(10)
    print_dramatic_text('Then, the crowd moves again. You move with them and get led to the training grounds.')
    print_dramatic_text('You are ushered off into a lonesome corner and a screen pops up before you.')
    print_dramatic_text(' \n< Who do you wish to fight? > \n< There are two options: Rise or Silent >')
    print_dramatic_text('< Fair warning, Silent is harder to defeat. You will be at a severe disadvantage if your stats are generally low.>')
    # player chooses their battle
    # two monsters, they have the same stats
    # when the monsters take damage, it will print it because identity was set
    monster_one = Monster(identity = 'Rise')
    monster_tres = Monster(identity = 'Silent')
    fight = input('Type 1 for Rise, 2 for Silent')
    if fight == '1':
        print_dramatic_text('You\'ve got this!')
        print_dramatic_text('A warmth embraces you, and you hear a familiar voice. \n"Have this gift."')
        monster_one.damage_to(20)
        print_dramatic_text('"Now it is up to you."')
        if player_one_l <= 12:
            print_dramatic_text('You feel the odds turning in your favor.')
            player_one_l += 5
            luck = str(player_one_l)
            print('Your Luck is now: ' + luck)
        if player_one_m <= 12:
            print_dramatic_text('You feel power swell within you.')
            player_one_m += 5
            magic = str(player_one_m)
            print('Your Magic is now: ' + magic)
        if player_one_s <= 12:
            print_dramatic_text('You feel your strength growing.')
            player_one_s += 5
            strength = str(player_one_s)
            print('Your Strength is now: ' + strength)
        print_dramatic_text('The monster rises. It charges at you as soon as it sees you.')
        atk = input('Would you like to... A: Hit \'em with Strength, B: Use Magic, or C: Use your Charm')
        if atk == 'A':
            if player_one_s >= 15:
                print_dramatic_text('You attack with all your might!')
                monster_one.damage_to(150)
                print_dramatic_text('Wonderful!')
            elif player_one_s >= 9:
                print_dramatic_text('You attack with all your might!')
                monster_one.damage_to(130)
                print_dramatic_text('Awesome!')
            else:
                print_dramatic_text('You attack with all your might!')
                monster_one.damage_to(100)
                print_dramatic_text('Awesome!')
        elif atk == 'B':
            if player_one_m >= 10:
                print('Good thing magic exists!')
                monster_one.damage_to(130)
            else:
                print('Magic is awesome!')
                monster_one.damage_to(100)
        elif atk == 'C':
            if player_one_c >= 10:
                print('You somehow charm the monster and make it stop moving...')
                print('As it stands, you hit it!')
                monster_one.damage_to(120)
            else:
                print('You somehow make the monster pause...')
                print('As it pauses, you hit it!')
                monster_one.damage_to(100)
        else:
            print_dramatic_text('Yikes! The monster lands an attack on you!')
            player_one.take_damage(50)
        print_dramatic_text('Rise does not let up.')
        player_one.take_damage(20)
        print_dramatic_text('That was pretty weak...')
        haha = input('Do you... \nA: Make fun of Rise, B: Exert mercy and heal yourself, or C: Attack')
        if haha == 'A':
            print_dramatic_text('You laugh at how weak Rise\'s hit was.')
            monster_one.damage_to(200)
            print_dramatic_text('You dimmed his light...')
        elif haha == 'B':
            print_dramatic_text('You take the moment to look within, you are above making fun of the blunder.')
            player_one.heal(50)
            print_dramatic_text('As you do that, the monster tries to attack you again, but fails.')
            monster_one.damage_to(150)
            print_dramatic_text('Rise suffered great embarrassment...')
        elif haha == 'C':
            print_dramatic_text('No mercy here!')
            if player_one_s <= 15:
                print_dramatic_text('You strike back!')
                monster_one.damage_to(150)
            elif player_one_m <= 15:
                print_dramatic_text('You fire back!')
                monster_one.damage_to(150)
            elif player_one_c <= 15:
                print_dramatic_text('You fire back!')
                monster_one.damage_to(100)
            else:
                print_dramatic_text('You give it your all!')
                monster_one.damage_to(80)
        else:
            print_dramatic_text('Secret fourth option! \nYou have a heart to heart with the monster.')
            if monster_one.hp > 0:
                print_dramatic_text('The monster agrees to leave you alone.')
                monster_one.damage_to(200)
                print_dramatic_text('A true winner who doesn\'t dim people\'s lights.')
                print_dramatic_text('You Win!! (The Real Ending)')
                print('*Final Stats*:')
                print('***************************')
                print('Name: ' + name)
                print('Species: ' + species)
                print('Role: ' + role)
                print('Strength: ' + strength + '\nMagic: ' + magic + '\nLuck: ' + luck + '\nIntelligence: ' + intelligence + '\nCharm: ' + charm + '\nHealing: ' + healing)
                print('***************************')
        # here just in case the player somehow dies...
        # sys.exit() ends the game
        if player_one.health >= 0:
            print('Game Over!')
            sys.exit()
        # ends the game if the monster dies
        # prints the stats after the game
        if monster_one.hp <= 0:
            print('You won!')
            input(' ')
            print('*Final Stats*:')
            print('***************************')
            print('Name: ' + name)
            print('Species: ' + species)
            print('Role: ' + role)
            print('Strength: ' + strength + '\nMagic: ' + magic + '\nLuck: ' + luck + '\nIntelligence: ' + intelligence + '\nCharm: ' + charm + '\nHealing: ' + healing)
            print('***************************')
            sys.exit()
    elif fight == '2':
        print_dramatic_text('\nGood luck. \nYou better hope your stats are high enough to help you...\n ')
        player_one.take_damage(80)
        input('Press "Enter" to see if your stats/fate help you...')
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
            rolluno = random.randint(1, 20)
            last_chance.append(rolluno)
            rolldos = random.randint(1, 20)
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
                    print_dramatic_text('Before you could even think about asking for mercy, you were silenced.')
                    player_one.take_damage(100)
    else:
        player_one.take_damage(200)
        if player_one.health <= 0:
            print('Game Over!')
            sys.exit()
    # the game will end automatically if the player has no health left
    if player_one.health <= 0:
        print('Game Over!')
        sys.exit()
    # continues the battle if player still isn't dead
    input(' ')
    print_dramatic_text('It seemed as if the monster was not going to move. Then a swift hit came your way.')
    print('Would you like to use one of your stats?')
    print('Intelligence: ' + intelligence + '\nStrength: ' + strength + '\nMagic: ' + magic + '\nLuck: ' + luck)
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
        one = random.randint(1, 20)
        chance.append(one)
        two = random.randint(1, 20)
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
    elif monster_tres.hp <= 0:
        print('You won!')
        input(' ')
    else:
        print_dramatic_text('The nightmare isn\'t over.')
        if player_one.health > 0:
            print_dramatic_text('Let\'s leave the rest to fate.')
            lastone = []
            you = random.randint(1, 6)
            lastone.append(you)
            andi = random.randint(1, 6)
            lastone.append(andi)
            go = 0
            i = 0
            while i < len(lastone):
                if lastone[i] > go:
                    go = lastone[i]
                else:
                    i += 1
        input('The roll you need is a 5...\nYou got... (Press Enter)')
        draw_d6(go)
        input('Continue. \n(Enter)')
        if go >= 5:
            print('Hooray!')
            print_dramatic_text('The monster is struck down and evaporated by an unknown force.')
            monster_tres.damage_to(200)
        else:
            print_dramatic_text('It has been decided.')
            player_one.take_damage(200)
    if player_one.health <= 0:
        print('Game Over!')
        sys.exit()
    elif monster_tres.hp <= 0:
        print('You won!')
        input(' ')
    else:
        print('How...')
        print('Nope.')
        sys.exit()
    
    print_dramatic_text('When you finish the battle, the world around you changes.')
    print_dramatic_text('You find you are once again in space.\n')
    print_dramatic_text('Is this truly your destiny?')
    print_dramatic_text('Until next time, ' + name)
    print('\n*New Stats*:')
    print('***************************')
    print('Name: ' + name)
    print('Species: ' + species)
    print('Role: ' + role)
    print('Strength: ' + strength + '\nMagic: ' + magic + '\nLuck: ' + luck + '\nIntelligence: ' + intelligence + '\nCharm: ' + charm + '\nHealing: ' + healing)
    print('***************************')
    sys.exit()
