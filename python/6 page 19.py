"""
Header

Author: Adiv
date: 2024-09-19
program:
1) ATM
2) Shapes
"""
#1

money_acc = float(input("How much money is in your account: $"))
choice_d_w = input("would you like to make a (d)eposit, or (w)ithdrawl: ")
cont = ""

choice_text = ""
if choice_d_w == "d":
    choice_text = "Deposit"
elif choice_d_w == "w":
    choice_text = "Withdrawl"
    cont = input("the withdrawl has a 5% fee, would you like to continue (y)es or (n)o: ")
    if cont == "n":
        print("you have $" + str(money_acc), "in your account")
else:
    print("invalid, input must be d,w ")

text_acc_input = "how much would you like to " + choice_text + ": $"
acc_input = 0

if cont != "n":
    acc_input=float(input(text_acc_input))
    

acc_difference = acc_input

if choice_d_w == "w":
    acc_difference = acc_input*(-1.05)

money_acc = money_acc + acc_difference

if money_acc < 0:
    print("you dont have enough money to make that transaction")
else:
    print("after your", choice_text, "you have $" + str(money_acc), "in yuor account." )






#2

from math import pi


shape = input("pick a shape, (c) circle, (t) triangle, (r) rectangle: ")

input_text = ""
two_i_text = ""
shape_text = ""

if shape == "c":
    input_text = float(input("What is the radius: "))
    shape_text = "Circle"
elif shape == "t":
    input_text = float(input("what is the base: "))
    two_i_text = float(input("what is the height: "))
    shape_text = "Triangle"
elif shape == "r":
    input_text = float(input("what is the length: "))
    two_i_text = float(input("what is the width: "))
    shape_text = "Rectangle"
else:
    print("invalid input must be c,t,r")

area = 0

if shape == "c":
    area=pi*input_text**2
else:
    area=input_text*two_i_text

print("the area of a", shape_text, "is,", round(area,2))