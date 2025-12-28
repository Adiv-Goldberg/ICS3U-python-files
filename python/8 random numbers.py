"""
many python libraries must be imported - 
loaded into memory with an explicit import line
"""

import random


int_roll1 = random.randint(1, 6)
int_roll2 = random.randint(1, 6)

roll_sum = int_roll1 + int_roll2

print("your rolls are:", int_roll1, "and", int_roll2)

if int_roll1 == int_roll2:
    print("you rolled doubles")
    if int_roll1 == 1:
        print("you rolled snake eyes")
elif (int_roll1 == 1 and int_roll2 == 2) or (int_roll1 == 2 and int_roll2 == 1):
    print("ace deuce")
elif roll_sum in [7,11]:
    print("winner")
else:
    print("loser")


colour = random.choice(["red","green","blue"])
value = random.choice([3,7,12,19])