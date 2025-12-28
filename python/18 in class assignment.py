"""
Author:Adiv
Date: 2025-01-14
Program:
a) asks user for length of a list
b) builds list with squares of 1 to the length of list above
c-d) print the squares in 2 different ways
e-f) lets user know if the list is longer than 10 items (or if not)
g-i/j) asks user what index of the list they want to be printed until they type -1 to quit
k) loop to find sum of the list
l) asks user if they want to replace numbers in list with random numbers 1-10
m) remove all evens from new list
"""
#functions
import random


def int_input(input_text):
    #looped function to make sure inputs are postive integers
    while True:
        output = input(input_text)
        if str.isdigit(output):
            break
        else:
            print("invalid input, must be a positive int. ")
        
    return int(output)
        

#main

#a) asks user for length of a list
len_list = int_input("how long should the list be: ")

#b) builds list with squares of 1 to the length of list above
square_list = []
for i in range(len_list):
    square_list.append((i+1)**2)

#c-d) print the squares in 2 different ways
square_string = ""
for i, square in enumerate(square_list):
    print(i+1, "squared is", square)
    square_string += str(square)
    if i + 1 != len_list:
        square_string += ", " 
print(square_string)

#e-f) lets user know if the list is longer than 10 items (or if not)
if len_list > 10:
    print("your list is longer than 10. ")
else:
    print("your list is shorter than 10. ")
    
#g-i/j) asks user what index of the list they want to be printed until they type -1 to quit
while True:
    list_output = input("what list item would you like to output (-1 to quit): ")
    if list_output == "-1":
        break
    elif str.isdigit(list_output):
        if int(list_output) >= len_list or int(list_output) < 0:
            print("invalid input, int is not in list range. ")
        else:
            print("list item", list_output, "is", square_list[int(list_output)])
    else:
        print("input invalid, must be a positive int. ")
        
#k) loop to find sum of the list
square_sum = 0
for square in square_list:
    square_sum += square
print("the sum of all the squares in the list is", square_sum)

#l) asks user if they want to replace numbers in list with random numbers 1-10
while True:
    do_random = input("do you want to replace every item in the list with a random number (y/n): ")
    if do_random in ["y","n"]:
        break
    else:
        print("invalid input, input must be (y) or (n). ")
if do_random == "y":
    for i in range(len_list):
        square_list[i] = random.randint(1,10)
    print("the new list is", *square_list, sep=", ")

    #m) remove all evens from new list
    new_square_list = []
    for i in square_list:
        if i % 2 != 0:
            new_square_list.append(i)
    square_list = new_square_list
            
    print("the new list without any even numbers is", *square_list, sep=", ")