"""
Author:Adiv
Date: 2024-11-01
Program:
1) program that outputs every integer from -10 to 10
2) Alter of program 1 to ask the user what number to start at and what number to end at.
3) every multiple of 5 from 1-10
4) Alter of program 3 so the user can choose the highest multiple of 5
5) Alter of program 3 again so the user inputs the multiple and the highest number to get to
6)  program that uses a while loop to keep printing out the line “hello world!” each time the
user inputs “y”. When they enter any other input, exit the loop
"""

#1

i = -10

while i <= 10:
    print(i)
    i += 1
    
#2

start = int(input("what number do you want to start at: "))
end = int(input("what number do you want to end at: "))

while start <= end:
    print(start)
    start += 1
    
#3

multiple = 5
num = 1

while num <= 10:
    print(multiple*num)
    num += 1

#4

multiple = 5
num = 1
end = int(input("choose the highest multiple of 5 to input: "))

while num <= end:
    print(multiple*num)
    num += 1
    
#5

multiple = int(input("multiples of what: "))
num = 1
end = int(input("choose the highest multiple of 5 to input: "))

while num <= end:
    print(multiple*num)
    num += 1
    
#6

while True:
    print("hello world!")
    choice = input("enter (y) to keep going anything else to exit: ")
    if choice != "y":
        break