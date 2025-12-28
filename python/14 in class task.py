"""
Author:Adiv
Date: 2024-11-05
Program:
1) area of a  from 3 inputs
2) sort of poker
"""

import random

#function

def trapezoidarea(a, b, h): #calculating area of trapezoid
    area = 0.5*(a+b)*h
    print("the area of the trapezoid is:", area)
    
    
def pokerwinnings(wager, first_roll, second_roll): #finding winnings of poker 
    if first_roll == second_roll:
        return 3*wager
    elif first_roll >= 4 and second_roll >= 4:
        return 2*wager
    else:
        return 0
    
def isfloat(string): #finding if a string can be turned into a float
    try: #find if it will crash
        float(string)
    except ValueError:
        return False
    else:
        return True
    
def floatinput (input_text): #while loop to ensure that the input ends up valid
    while True:
        inp = input(input_text)
        if isfloat(inp):
            break
        else:
            print("invalid input,", inp, "is not a number. ")
    return float(inp)
    
#main code

#1

#getting inputs
side_a = floatinput("enter side a: ")
side_b = floatinput("enter side b: ")
side_h = floatinput("enter side h: ")

#calling function for area
trapezoidarea(side_a, side_b, side_h)

""" 
Questions

a) which line declares the method: line 13 "def trapezoidarea(a, b, h):"
b) which line calls the method: line 53 "trapezoidarea(side_a, side_b, side_h)"
c) what are the arguments: side_a, side_b, side_h
d) what are the parameters: a, b, h
"""

#2

#fining bet
bet = floatinput("enter a bet in dollars: $")
input("hit enter to get your 2 cards ")

#finding rolls
roll1 = random.randint(1,6)
roll2 = random.randint(1,6)

#printing rolls
print("your cards are", roll1, "&", roll2)

#calling function to find winnings and print them
winnings = pokerwinnings(bet, roll1,roll2 )
print("you won $" + str(winnings))