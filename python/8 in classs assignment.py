"""
Author: Adiv Goldberg
Date: 2024-09-26
program:
1) user purchases tshirt (small, medium, and large) and the total cost is outputed
2) adding on to 1, if they buy less than 20 shirts there is an additional fee
   if they buy more than 50 shirts there is a discount
3) adding on to 2, if they buy over 100 shirts the extra shirts are discounted by $5 each
"""
#1

# constant variables
SMALL_COST = 20
MEDIUM_COST = 25
LARGE_COST = 30
TAX = 1.13

# other variables
num_small = int(input("how many small shirts do you want: "))
num_medium = int(input("how many medium shirts do you want: "))
num_large = int(input("how many large shirts do you want: "))
num_shirts = num_small + num_medium + num_large

#finding cost
shirt_total = round((SMALL_COST*num_small + num_medium*MEDIUM_COST + num_large*LARGE_COST)*TAX,2)

#print the cost
print("The total cost of", str(num_small), "Small shirts,", str(num_medium), "medium shirts, and", num_large, "large shirts is $" + str(shirt_total), "after tax.")

#2

#finding fee/discount
fee = 0
if num_shirts < 20:
    fee = 35
    print("since you have purchased less than 20 shirts a $35 fee will be added (berfore tax). ")
elif num_shirts > 50:
    fee = -15
    print("since you have purchased more than 50 shirts a $15 discount will be added (berfore tax). ")

#finding cost
shirt_total = round((SMALL_COST*num_small + num_medium*MEDIUM_COST + num_large*LARGE_COST + fee)*TAX,2)

#print the cost if there are changes
if fee != 0:
    print("The total cost of", str(num_small), "Small shirts,", str(num_medium), "medium shirts, and", num_large, "large shirts is now $" + str(shirt_total), "after tax & fees/discounts.")

#3

# finding discount for shirts over 100
discount_100 = 0
num_discount = num_shirts - 100

if num_shirts > 100:
    discount_100 = num_discount*5
    print("since you have purchased more than 100 shirts, a $5 discount will be applied to", str(num_discount), "of them, for a total discount of $" + str(discount_100))

#finding cost
shirt_total = round((SMALL_COST*num_small + num_medium*MEDIUM_COST + num_large*LARGE_COST + fee - discount_100)*TAX,2)

#print the cost if there are changes
if discount_100 != 0:
    print("The total cost of", str(num_small), "Small shirts,", str(num_medium), "medium shirts, and", num_large, "large shirts is now $" + str(shirt_total), "after tax, fees/discounts, & and bulk discounts.")
