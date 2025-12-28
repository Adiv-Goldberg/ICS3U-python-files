"""
Program: Football or Baseball tickets
Author: Klevis Belegu and Adiv Goldberg
Date: 9/17/2024
"""
from copyreg import pickle
from math import pi

#1

item_price = float(input("what is the price of your item: $"))
province =  input("are you in (o) ontario, (q), quebec, or (a) alberta: ")

tax = 0
if province == "o":
    tax=1.13
elif province == "q":
    tax = 1.15
elif province == "a":
    tax = 1.05
else:
    print("invalid input must be o,q,a ")

cost = round(item_price*tax,2)

print("the cost of your item after tax is: $" + str(cost))

#3
balcony = 20
orchestra = 16
vip = 35

tix_num = int(input("How many tickets do you want to buy (if you order < 10 there is a surcharge of $6.00): "))
tix_type = input("do you want (b) balcony $" + str(balcony) + ", (o) orchestra $" + str(orchestra) + ", or (v) VIP tickets" + str(vip) + ": ")

tix_cost = 0
tix_text= ""

if tix_type == "b":
    tix_cost = balcony
    tix_text= "Balcony"
elif tix_type == "o":
    tix_cost = orchestra
    tix_text= "otchestra"
elif tix_type == "v":
    tix_cost = vip
    tix_text= "VIP"
else:
    print("invalid input must be b,o,v")

total_tix_cost = tix_cost*tix_num

print("The cost of", tix_num, tix_text,"tickets is $" + str(total_tix_cost))

#4 ATM

money = float(input("How much money do you have in your account? "))
atm_option = input("Would you like to make a (d) deposit or a (w) withdrawal? ")
if atm_option == "d":
    float(input("How much money would you like to deposit? 50-500"))
    print("Your total balance is now $", money) # unfinished

elif atm_option == "w":
    float(input(" How much money would you like to withdrawal? 50-500")) # unfinished

#5

shape = input("pick a shape, (c) circle, (t) triangle, (r) rectangle")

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