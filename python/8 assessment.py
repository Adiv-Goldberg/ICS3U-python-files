"""
Author:Adiv
Date: 2024-09-24
Program:
1) 2 die rolling game
2) mini number war
"""

import random

#1

roll_1 = random.randint(1,6)
roll_2 = random.randint(1,6)

print("your rolls are,",roll_1, "and", roll_2)

if roll_1 in [2,4,6]:
    print("roll 1 is even")
else:
    print("roll 1 is odd")

if roll_2 in [2,4,6]:
    print("roll 2 is even")
else:
    print("roll 2 is odd")

if roll_1 in [2,4,6] and roll_2 in [2,4,6]:
    print("EVENS")
elif roll_1 in [1,3,5] and roll_2 in [1,3,5]:
    print("ODDS")

if roll_1 == roll_2:
    print("DOUBLES")
elif (roll_1 == 1 and roll_2 == 6) or (roll_1 == 6 and roll_2 == 1):
    print("BIG opposites")
elif (roll_1 == 2 and roll_2 == 5) or (roll_1 == 5 and roll_2 == 2):
    print("MEDIUM opposites")
elif (roll_1 == 3 and roll_2 == 4) or (roll_1 == 4 and roll_2 == 3):
    print("SMALL opposites")

#2

input("hit enter to roll: ")

user_roll = random.randint(1,6)
comp_roll = random.randint(1,6)

print("You rolled a", user_roll)
print("the computer rolled a", comp_roll)

if user_roll > comp_roll:
    if user_roll in [2,4,6]:
        print("You won!")
    else:
        print("You lost")
elif user_roll < comp_roll:
    if user_roll in [2,4,6]:
        print("You lost")
    else:
        print("You Won!")
else:
    print("you tied.")