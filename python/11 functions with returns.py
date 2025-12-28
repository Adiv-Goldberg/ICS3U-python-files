"""
import random
import math

roll = random.randint(1,6)
# variable: roll sotre the return of the random.randit function

X = math.pow(3,4)
"""

def add3 (num1,num2,num3):
    add3 = num1 + num2 + num3
    return add3

def getperi(L,W):
    getperi = 2*(L+W)
    return getperi 


# main code

value = add3(2,4,6)

print("the value is", value)

len = float(input("length: "))
wid = float(input("width: "))
peri = getperi(len,wid)
print("the perimeter is", peri)