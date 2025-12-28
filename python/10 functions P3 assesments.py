"""
Author:Adiv
Date: 2024-10-08
Program:
1) radius --> circumfrence
2) same radius -- > area
3) number --> sqrt (custom message if negative)
4) A, B, C --> quadratic roots (custom message if no roots)
"""

from math import pi
import math

#functions

def circumfrence(radius): #finding circumfrence
    circumfrence = 2*pi*radius
    print("the circumfrence is", round(circumfrence,2))

def area (radius): # finding area
    area = pi*(radius**2)
    print("the area is", round(area,2))

def squareroot(num): # finding sqrt
    squareroot = 0
    if num < 0:
        print("Error, the number must be 0 or positive. ")
    else:
        squareroot = num**0.5
        print("the square root of", num, "is", round(squareroot,2))

def quadraticroots(a,b,c): #finding quadratic roots
    
    root1 = 0
    root2 = 0
    descriminant = (b**2) - (4*a*c)
    if descriminant < 0:
        print("no roots")
    elif a == 0:
        print("a must not be 0. ")
    else:
        root1 =  (-b + descriminant**0.5) / (2*a)
        root2 = (-b - descriminant**0.5) / (2*a)
    
    
    if descriminant == 0:
        print("the root is", round(root1,2))
    elif descriminant > 0:
        print("the roots are:", round(root1,2), "&", round(root2,2))

# main code

#finding radius
inp_radius = float(input("what is the radius of your circle: "))

#calling circ & area

circumfrence(inp_radius)
area(inp_radius)

#finding num to sqrt
sqrt_num = float(input("what number do you want to square root: "))

#calling sqrt
squareroot(sqrt_num)

#finding A, B, C
a_quad = float(input("what is the A value of your quadratic: " ))
b_quad = float(input("what is the B value of your quadratic: " ))
c_quad = float(input("what is the C value of your quadratic: " ))

#calling quadratic roots
quadraticroots(a_quad,b_quad,c_quad)