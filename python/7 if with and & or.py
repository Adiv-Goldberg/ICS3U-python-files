choice = input("do u wanna continue (Y),(N)")

#1
if choice == "y" or choice == "Y" or "yes":
    print("yes")

#2
if choice in ["y","Y","Yes"]:
    print("yes")


age = int(input("what is your age"))
cit = input("are you a citezen (y), (n): ")

if cit == "y" and age >= 18:
    print("you are eligible to vote")