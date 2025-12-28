"""
#hello world 5 times

i = 0 #counter variable

while i < 5:
    print(i, "hello world")
    i += 1 #add 1 to i each time
    
# count down from 10 to 0 in 2s

i = 10

while i >= 0:
    print(i)
    i -= 2
    
# quit when number is negative

num = 1

while num >= 0:
    num = float(input("input a positive number to continue or a negative number to quit: "))
    

userchoice = "y"

while userchoice == "y":
    userchoice = input("do you want to keep playing (y/n): ")
    
# 4-8 by 0.25

i = 4

while i <= 8:
    print(i)
    i += 0.25
    
# using a boolean

playagain = True

while playagain: #same as playagain == true
    playagain = input("play again (y/n): ")
    if playagain == "n":
        playagain = False
        
# loop break

while True: #will always happen
    userchoice = input("hit enter to play again or (q) to quit: ")
    if userchoice == "q":
        break
    
"""

#1

i = 0 
while i < 3:
    print("hello world")
    i += 1

#2

i = 0
while i < 5:
    print(i)
    i += 1
    
#3

i = 5
while i > 0:
    print(i**2)
    i -= 1
    
#4

name = input("what is your name: ")
count = int(input("how many times do you want to run it: "))

while count > 0:
    print(name)
    count -= 1
    
#5
    
number = 5
while number <= 100:
    print(number)
    number += 5
    
# 6

number = int(input("multiples of what number: "))
multiple = 1

while multiple <= 10:
    print(number*multiple)
    multiple += 1
    
#7

times = int(input("how many times: "))

while times > 0:
    print("hello world")
    times -= 1
    
#8

keeplooping = True
loops = 1

while keeplooping:
    print("you looped", loops, "times")
    loops += 1
    choice = input("loop again (y/n): ")
    if choice == "n":
        keeplooping = False
        
#9

import random

while True:
    userinput = input("hit eneter to generate a random number or (q) to quit: ")
    if userinput != "q":
        print("your number is", random.randint(1,10))
    else:
        break