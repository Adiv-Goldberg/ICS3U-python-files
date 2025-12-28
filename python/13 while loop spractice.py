# Sierra & Adiv
# 11/7/2024
# WHILE LOOPS PRACTISE NEW BOOKLET

import random

# 1)

val = int(input("enter a number 1-20: "))
i = 0

while i < 100:
    print(random.randint(1,val))
    i += 1


# 2)

num = int(input("enter a  number to add previous positive integers to: "))
num = (num+1)*(num/2)
print(int(num))


#3

n = 0
sum_score = 0
score = 0
while True:
    score = float(input("enter a test score, 0 to quit: "))
    if score == 0:
        break
    else:
        sum_score += score
        n += 1

avg_score = sum_score/n
print("the average is:", avg_score)



#4/5

wins = 0
ties = 0
losses = 0
playAgain = True

while True: 
    #####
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
        ties += 1
    elif (user_move in ["r","R","rock"] and comp_move == "Scissors") or (user_move in ["p","P","paper"] and comp_move == "Rock") or (user_move in ["s","S","scissors"] and comp_move == "Paper"):
        result_text = "You win"
        wins += 1
    else:
        result_text = "You lost"
        losses += 1

    #outputs
    print("you played", user_text)
    print("the computer played", comp_move)
    print(result_text)
    
    ######

    print("you have", wins, "wins,", losses, "losses,", ties, "ties.")

    playAgain = input("click anything to play again or (q) to quit: ")
    if playAgain == "q":
        break


