

bill = float(input("how much was the bill: "))

do_tip = input("do you want to tip? (y/n): ")

tip = 0

if do_tip == "y":
    tip = float(input("how much is your tip: "))

total = bill + tip

print("your total is: $", total)

# v2

bill = float(input("how much was the bill: $"))

tip = float(input("how much do you want to tip: $"))

print("your total is: $", total)