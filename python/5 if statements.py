user_num = int(input("pick a number between 1-10: "))

if user_num <= 5:
    print("your number is <= 5")
else:
    print("your number is > 5")

#v2

if user_num < 1:
    print("invalid: number must be >=1")
elif user_num >10:
    print("invalid: number must be <= 10")
elif user_num <= 5:
    print("your number is <= 5")
else:
    print("your number is > 5")

#if w/strings

team = input("what is your favourite hockey team: ")
if team == "leafs":
    print("go leafs go")
elif team == "sens":
    print("go sens go")
else:
    print("boo")

#test grade

grade = float(input("what is your test grade: "))

if grade<50:
    print("you failed")
else:
    print("you passed")

#fav band

band=input("what is your favourite band")

if band=="the merge":
    print("you have good taste")
else:
    print("“you need more CHAT spirit!")


#nested ifs

num1 = input("pick a number 1-10: ")
num2 = input("pick a another number 1-10: ")

if num1 == num2:
    print("they are equal")
    if num1 >= 5:
        print("big")
    else:
        print("small")
else:
    print("numbers are different")