# these are constants

CEREAL_COST = 4.00
FRUIT_COST = 2.50

# getting user input

cerealCount = int(input("How many boxes of cereal do you want to buy? "))
fruitCount = int(input("How many fruit salads do you want to buy? "))

# calculate total cost

totalCost = cerealCount*CEREAL_COST + fruitCount*FRUIT_COST

# output nicely

print("The total cost of", cerealCount,"cereals and", fruitCount,"fruits is $",totalCost)