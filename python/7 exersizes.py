"""
header
"""
#1
fav_color = input("what is your favourite color: ")

if fav_color in ["red","green","blue"]:
    print("your favourite color is primary ")
elif fav_color in ["cyan","magenta","yellow"]:
    print("your favourite color is secondary")
else:
    print("your favourite color is not primary or secondary. ")

#`2`

what_grade = int(input("what grade are you in: "))
meal_choice = input("do you prefer (l)unch or (d)inner: " )

meal_text = ""
grade_text = ""

if what_grade in [9,10]:
    grade_text = "junior "
elif what_grade in [11,11]:
    grade_text= "senior "
else:
    print("invalid grade must be 9-12 ")

if meal_choice == "l":
    meal_text = "lunch "
elif meal_choice == "d":
    meal_text = "dinner "
else:
    print("invalid grade must be l,d ")

print(grade_text,meal_text)