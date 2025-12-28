"""
Header

Author: Adiv
date: 2024-09-13
program:
1) user enters 4 test marks, and it tells them if they made honour roll (or not)
2) user tries to guess number bewteen 1-10
"""

#1
mark_1 = float(input("what was the mark on your 1st test: "))
mark_2 = float(input("what was the mark on your 2nd test: "))
mark_3 = float(input("what was the mark on your 3rd test: "))
mark_4 = float(input("what was the mark on your 4th test: "))

f_mark = round((mark_1+mark_2+mark_3+mark_4)/4,1)

if f_mark >= 80:
    print("You made honour roll! your mark was: " + str(f_mark) + "% you needed an 80%.")
else:
    print("You didn't make honour roll. your mark was: " + str(f_mark) + "% you needed an 80%.")

#2

NUM = int(4)
n_guess = int(input("Try to guess my chosen numnber, it is between 1-10: "))

if n_guess == NUM:
    print("you guessed my number, it was", NUM)
elif n_guess < NUM:
    print("your guess was too low. ")
else:
    print("your guess was to high. ")