"""
Header

Author: Adiv
date: 2024-09-10
program:
1) user enters name and give a greeting
2) cube a input float
3) three tests averaged (floats)
4) radius --> circumfrence and area
"""

from math import pi


name = input("enter your full name: ")
print("Hello,", name + ", nice to meet you.")

cube=float(input("enter a number to be cubed: "))
cube_val=round(cube**3,2)
print("Your number cubed is:", cube_val)

test_1=float(input("Enter the 1st kids test score: "))
test_2=float(input("Enter the 2nd kids test score: "))
test_3=float(input("Enter the 3rd kids test score: "))
test_avg=round((test_1 + test_2 + test_3)/3,2)
print("The class average is:",test_avg)

radius=float(input("Enter the radius of a circle: "))
circumfrence=round(2*pi*radius,2)
area=round(pi*radius**2,2)
print("The circumfrence of this circle is:", circumfrence)
print("The area is:",area)
