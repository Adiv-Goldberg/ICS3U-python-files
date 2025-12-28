"""
Author:Adiv
Date: 2024-09-24
Program:
1) rock paper scissors game
2) The user has 5 tries to guess a random number between 0-99
   after each gues they are told if the number is higher or lower
   if they lose they i have chance to guess 2 numbers between 1-10
"""

#1

import random

#player moves
user_move = input("play (r)ock, (p)aper, or (s)cissors: ")
comp_move = random.choice(["Rock","Paper","Scissors"])

user_text = ""
result_text = ""

#changin input to proper format
if user_move in ["r","R","rock"]:
    user_text = "Rock"
elif user_move in ["p","P","paper"]:
    user_text = "Paper"
else:
    user_text = "Scissors"

#finding out who won
if user_text == comp_move:
    result_text = "You tied."
elif (user_move in ["r","R","rock"] and comp_move == "Scissors") or (user_move in ["p","P","paper"] and comp_move == "Rock") or (user_move in ["s","S","scissors"] and comp_move == "Paper"):
    result_text = "You win"
else: 
    result_text = "You lost"

#outputs
print("you played", user_text)
print("the computer played", comp_move)
print(result_text)

#2 The user has 5 tries to guess a random number between 0-99 after each gues they are told if the number is higher or lower. if they lose they i have chance to guess 2 numbers between 1-10

input("click enter to play the number guessing game: ")

num_rand = random.randint(0,99)

guess_1 = int(input("I am thinking of a number 0-99 you have 5 guesses to guess it right, what is your first guess: "))

guess_2 = ""
guess_3 = ""
guess_4 = ""
guess_5 = ""

last_rand_num_1 =  random.randint(1,10)
last_rand_num_2 =  random.randint(1,10)
last_guess_1 = ""
last_guess_2 = ""

if guess_1 == num_rand:
    print("You Guessed My number!")
else:
    if num_rand > guess_1:
        print("the number is higer. ")
    else:
        print("the number is lower. ")
    guess_2 = int(input("What is Your 2nd Guess: "))
    if guess_2 == num_rand:
        print("You Guessed My number!")
    else:
        if num_rand > guess_2:
            print("the number is higer. ")
        else:
            print("the number is lower. ")
        guess_3 = int(input("What is Your 3rd Guess: "))
        if guess_3 == num_rand:
            print("You Guessed My number!")
        else:
            if num_rand > guess_3:
                print("the number is higer. ")
            else:
                print("the number is lower. ")
            guess_4 = int(input("What is Your 4th Guess: "))
            if guess_4 == num_rand:
                    print("You Guessed My number!")
            else:
                if num_rand > guess_4:
                    print("the number is higer. ")
                else:
                    print("the number is lower. ")
                guess_5 = int(input("What is Your 5th Guess: "))
                if guess_5 == num_rand:
                    print("You Guessed My number!")
                else:
                    print("you are out of guesses, my number was,", num_rand, "but you have 1 more chance to win. ")
                    last_guess_1 = int(input("i have a number 1-10 what is it: "))
                    last_guess_2 = int(input("i another have a number 1-10 what is it: "))
                    print("you guessed,", last_guess_1, "&", last_guess_2, "the numbers were,", last_rand_num_1, "&", last_rand_num_2)
                    if (last_guess_1 == last_rand_num_1 and last_rand_num_2 == last_guess_2) or (last_guess_2 == last_rand_num_1 and last_guess_1 == last_rand_num_2):
                        print("you won! ")
                    else: print("You lost. ")    

                    