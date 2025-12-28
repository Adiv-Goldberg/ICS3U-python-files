"""
1) finding circumfrence with radius
2) finding area with radius
3) finding total with price and tax%
    
"""

import math

#functions
def getCircumfrence(r): #finding circumfrence
    circ = 2*math.pi*r
    return circ

def getArea (r): # finding area
    circ = math.pi*(r**2)
    return circ

def gettax (p,t):
    gettax = p * (1+(t/100))
    return gettax

#main

radius = float(input("what is the radius: "))
circumfrence = getCircumfrence(radius)
area = getArea(radius)

print("the circumfrence is", round(circumfrence,2))
print("the area is", round(area,2))

price = float(input("what is the price of your item: $"))
tax = float(input("what is the tax percentage of your item: "))
total = gettax(price,tax)

print("with an item costing", price, "with a tax of", tax, "% the toal is", round(total,2))