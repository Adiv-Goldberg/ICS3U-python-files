import random

#functions

def roll_output(roll_1,roll_2):
   
    print("your rolls are", roll_1, "&", roll_2)
    
    rollsum = roll_1 + roll_2
    
    if rollsum == 2:
        print("snake eyes")
    elif rollsum in [7,11]:
        print("winner")
    else:
        print("loser")

# main code

roll1 = random.randint(1,6)
roll2 = random.randint(1,6)
roll_output(roll1,roll2)

