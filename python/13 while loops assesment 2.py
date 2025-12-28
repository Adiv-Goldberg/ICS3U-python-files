"""
Author:Adiv
Date: 2024-11-05
Program:
1) A while loop that asks the user if they want to generate a random number between 1-100. It
keeps generating and outputting a random number until they input “n”
2) Program that asks the user to input their name then outputs it to the screen 10 times using a
while loop with a counter variable.
3) Modify (2) so that the user also inputs how many times they want their name output, before the
while loop begins
4) Ask the user to input a large number (e.g. 1000) and a divider between 1 and 10 to divide it by
(e.g. 7). The program should output every number up to their big number that is evenly divisible
by their divider (e.g. 7, 14, 21, …, 996).
5) A user inputs a number, then the program outputs a multiplication table for that number that
goes up to 20. E.g. if they chose 5, it should output the value of 1 x 5, 2 x 5… all the way to 20 x 5
6) Modify (5) so the user can specify where to start and end the table, e.g. the user can make it go
from 4-9, 4 x 5 = 20…, 9 x 5 = 45.
7) Write a program similar to Fibonacci, but instead, it multiplies the previous two numbers
together. The user should decide how many times to iterate the loop (as opposed to ending it at
a value of 1000, which is what I did).
8) Write a program that calculates the factorial of a number chosen by the user
"""
import random

#1

doRoll = ""
while doRoll != "n":
    doRoll = input("type anything to roll or (n) to quit: ")
    if doRoll != "n":
        print(random.randint(1,100))
              
#2

name = input("what is your name: ")
i = 1

while i <= 10:
    print(name)
    i += 1
    
#3

name = input("what is your name: ")
count = int(input("how many times do you want to show your name: "))
i = 1

while i <= count:
    print(name)
    i += 1

#4

large = int(input("enter a large number: "))
small = int(input("enter a small number: "))
num = 1
total = small * num

while total <= large:
    print (total)
    num += 1
    total = small*num
#5

choice = int(input("enter a number: "))
num = 1

while num <= 20:
    print(choice*num)
    num += 1
    
#6

choice = int(input("enter a number: "))
num = int(input("what number do you want to start the multiplication table at: "))
endNum = int(input("what number do you want to end the multiplication table at: "))


while num <= endNum:
    print(choice*num)
    num += 1
    
#7

current = 2
num1 = 2
num2 = 2
run = int(input("how many times do you want to run the loop: "))
i = 1

while run >= i :
    print(current)
    num2 = num1
    num1 = current
    current = num1*num2
    i += 1
    
#8

fact = int(input("enter a number to be factorialed: "))
n = fact - 1

while n > 0:
    fact *= n
    n -= 1
      
print(fact)