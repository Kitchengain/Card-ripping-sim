import json
import time
import math
import random

def save_data(data):
    with open('savedMoney.json','w') as file:
        json.dump(data,file,indent=4)

def load_data():
    try:
        with open('savedMoney.json','r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {'money': 30}

def shop():
    global playerdata
    while True:
        print(12*'-'+'Welcome to the booster shop'+'-'*12)
        print('Currency: $'+str(playerdata['money'])+'\nPick a booster pack:\n' + '\n1) Normal booster ($10)'+'\n2) Rare booster ($45)'+'\n3) Legendary booster ($100)\n4) Ultra booster ($250)\n')
        try:
            buy = int(input('----------> '))
            if buy > 0 and buy < 5:
                if buy == 1 and playerdata['money'] >= 10:
                    print('You have bought a Normal booster!')
                    playerdata['money'] -= 10
                    break
                elif buy == 2 and playerdata['money'] >= 45:
                    print('You have bought a Rare booster!')
                    playerdata['money'] -= 45
                    break
                elif buy == 3 and playerdata['money'] >= 100:
                    print('You have bought a Legendary booster!')
                    playerdata['money'] -= 100
                    break
                elif buy == 4 and playerdata['money'] >= 250:
                    print('You have bought an Ultra booster!')
                    playerdata['money'] -= 250
                    break
                else:
                    time.sleep(1)
                    print('Not enough money!')
                    if playerdata['money'] < 10:
                        return 'broke'
                    time.sleep(1)
        except ValueError:
            print('\nTry again\n')
            time.sleep(1)
    return buy

def rip(pack):
    global playerdata
    if pack == 'Normal booster pack':
        crit = random.randint(1,100)
        if crit > 95:
            value = random.randint(40,80)
            playerdata['money'] += value
        else:
            value = random.randint(1,30)
            playerdata['money'] += value
    elif pack == 'Rare booster pack':
        crit = random.randint(1,100)
        if crit > 95:
            value = random.randint(100,150)
            playerdata['money'] += value
        else:
            value = random.randint(15,70)
            playerdata['money'] += value
    elif pack == 'Legendary booster pack':
        crit = random.randint(1,100)
        if crit > 95:
            value = random.randint(300,500)
            playerdata['money'] += value
        else:
            value = random.randint(50,165)
            playerdata['money'] += value
    elif pack == 'Ultra booster pack':
        crit = random.randint(1,100)
        if crit > 95:
            value = random.randint(600,999)
            playerdata['money'] += value
        else:
            value = random.randint(175,350)
            playerdata['money'] += value
    print('Your card value is $'+str(value))
    save = input('Do you wish to save the game with $'+str(playerdata['money'])+'? (y/n): ')
    if save.lower() == 'y':
        save_data(playerdata)
        print('Game saved!')
    

def ask():
    global b
    while True:
        if b == 1:
            b = 'Normal booster pack'
        elif b == 2:
            b = 'Rare booster pack'
        elif b == 3:
            b = 'Legendary booster pack'
        elif b == 4:
            b = 'Ultra booster pack'
        else:
            break
        Open = input('Would you like to open your '+b+'? (y/n): ')
        time.sleep(1)
        if Open.lower() == 'y':
            print('You opened ur pack')
            time.sleep(1)
            rip(b)
            time.sleep(1)
            b = shop()
        elif Open.lower() == 'n':
            shop()
playerdata = load_data()
b = shop()
ask()
print('You are broke!')
