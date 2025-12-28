"""
Header

Author: Adiv
date: 2024-09-12
program:
1) user enters radius and is given circumference and area
2) user inputs 3 amounts of food items and toal cost is given
"""
from math import pi


radius = float(input("Radius of a circle: "))
circumference = round(2*pi*radius,2)
area = round(pi*radius**2,2)

print("the area of the circle is:",area,"and the circumfrence is:", circumference)

CEREAL_COST = 4.53
FRUIT_COST = 2.67
SNACK_COST = 9.99

cereal_amt=int(input("boxes of cereal purchased: "))
fruit_amt=int(input("number of fruit purchased: "))
snack_amt=int(input("number of snacks purchased: "))

total_price = round(cereal_amt*CEREAL_COST + fruit_amt*FRUIT_COST + snack_amt*SNACK_COST,2)
with_tax = total_price*1.13

print("The total cost of", cereal_amt,"cereal boxes,", fruit_amt,"fruits and,",snack_amt,"snacks is $", total_price ,", adding a 13% tax gives you $",with_tax)
