"""
Header

Author: Adiv
date: 2024-09-13
program:
1) finds subtotal of tickets price
2) cost of groceries
"""

howMany = int(input("how many  tickets do you want to buy: "))
M = 10
E = 15

type = input("do you want matinee (m) or evening (e), evening costs $15, Matinee costs $10: ")

cost=0
if type == "m":
    cost=M
elif type == "e":
    cost=E
else:
    print("Invalid response must be \"e\", or \"m\"")

tixCost = round(howMany*cost,2)
tixTax = round(tixCost*1.13,2)

print("You bought", howMany, type, "Tickets For", cost, "Each, which is a total of: $" + str(tixCost),"and $" + str(tixTax), "after tax." )

#2




    