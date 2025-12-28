""" 
Practice Exercises:
1) output all multiples of 5 from -25 up to 25 using a while loop
2) repeat (1) using a for loop
3) add to (2) instead of outputting them, append them to a list and output the list at the end
4) make a while loop that asks the user to enter test scores. Every time they enter a score, append it to a list. (enter 0 to quit). After quitting, use a for loop to go through the list and output every test score, like this:
Test 1: 86
Test 2: 74
etc.
5) make a while loop that asks the user to enter foods they like. Append those foods to a list. The user can quit by entering "q". After quitting, the program should output the whole list. Then, the program should output a random food from the list (generate a random number from 0 to len(list) to do this)
6) adding to (5) ask the user for a food they want to remove from the list. If the food is in the list, it should remove it and output the new list. If the food is not in the list, give an error message
7) Ask the user how many dice they want to roll. Make a list of that length and append that many random die rolls 1-6 to the list. Then use a for loop to go through your die rolls and count how many times the number 5 occurred output this.
8) make a 25-item list of random numbers between 1-10. Then use another for loop to remove all values from the list that are multiple of 3.
"""
import random

#1
i = -25
while i <= 25:
    print(i)
    i += 5
    
#2
for i in range(-25,26,5):
    print(i)
    
#3
my_list = [i for i in range(-25,26,5)]
print(*my_list)

#4
test_scores = []

while True:
    new_score = input("enter a test score or (q) to quit: ")
    while not str.isdigit(new_score) and new_score != "q":
        print("invalid input.")
        new_score = input("enter a test score or (q) to quit: ")
    if new_score == "q":
        break
    test_scores.append(new_score)
    
for i,score in enumerate(test_scores):
    print(f"test {i+1}: {score}%")
    
#5/6
foods = []

while True:
    new_food = input("enter a food or (q) to quit: ")
    while not str.isdigit(new_score) and new_score != "q":
        print("invalid input.")
        new_food = input("enter a food or (q) to quit: ")
    if new_food == "q":
        break
    foods.append(new_food)
print(*foods,sep=", ")
print(f"random food: {foods[random.randint(0,len(foods)-1)]}")

do_r_food = input("do you want to remove a food from the list (y/n):")
while do_r_food not in ["y","n"]:
    print("invalid input")
    do_r_food = input("do you want to remove a food from the list (y/n):")
    
while do_r_food == "y":
    r_food = input("what food do you want to remove: ")
    foods = [i for i in foods if i != r_food]
    print(*foods,sep = ", ")
    do_r_food = input("do you want to remove a food from the list (y/n):")
    while do_r_food not in ["y","n"]:
        print("invalid input")
        do_r_food = input("do you want to remove a food from the list (y/n):")
    
#7

num_roll = input("how many dice do you want to roll: ")
while not str.isdigit(num_roll):
        print("invalid input.")
        num_roll = input("how many dice do you want to roll: ")


rolls = [random.randint(1,6) for i in range(int(num_roll))]
print(*rolls, sep = ", ")
num_5s = sum(i == 5 for i in rolls)
print(f"there are {num_5s} 5s in the rolls")


#8 

rand_nums = [random.randint(1,10) for i in range(25)]
print(*rand_nums, sep =", ")
r_3s = [i for i in rand_nums if i % 3 != 0]
print(*r_3s, sep = ", ")