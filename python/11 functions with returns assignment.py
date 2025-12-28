"""
Author:Adiv
Date: 2024-10-22
Program:
1) honour roll if they averaged above 80 on 2 scores they made honouroll
2) 2 pythagreon theorem methods to find c from AB & 2nd method to find B from a,c
3) find b or c from a,c or a,b
"""

# functions

def honourroll (score1, score2, score3):
    avg = (score1 + score2 + score3)/3
    return avg > 80
          
def pythC (a,b):
    c=(a**2 + b**2)**0.5
    return c

def pythB (a,c):
    b=(c**2 - a**2)**0.5
    return b

def pythFull (num1,num2,solve_for):
    max = num1
    min = num2
    if num2 > num1:
        max = num2
        min = num1
    sign = -1
    if solve_for == "c":
        sign = 1
    ans = (max**2 + (sign*(min**2)))**0.5
    return ans

# main code

# find scores and avg
s1 = float(input("Enter course 1 grade: "))
s2 = float(input("Enter course 2 grade: "))
s3 = float(input("Enter course 3 grade: "))

# get an print results
is_honour = honourroll(s1, s2, s3)
honour_text = ""
if is_honour == True:
    honour_text = "You made honour roll"
else:
    honour_text = "You didn't make honour roll"

print(honour_text)

#find C
ac = float(input("Enter side A: "))
bc = float(input("Enter side B: "))
ans_c = pythC(ac,bc)

print("Side C is", round(ans_c,2))
    
#find B
ab = float(input("Enter side A: "))
cb = float(input("Enter side C: "))
ans_b = pythB(ab,cb)

print("Side B is", round(ans_b,2))

#find b or c
find_1 = float(input("Enter side 1: "))
find_2 = float(input("Enter side 2: "))
find_var = input("are you solving for (b) or (c): ")

#call funtion and print answer
ans_find = pythFull(find_1,find_2,find_var)

print("Side", find_var, "is:", round(ans_find,2))

