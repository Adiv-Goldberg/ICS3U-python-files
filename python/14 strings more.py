
from math import pi


string1 = "njin"
string2 = "1234"

if str.isdigit(string1):
    print("number")
else:
    print("not number")
    
if str.isdigit(string2):
    print("number")
else:
    print("not number")
    
#make a method to find if its a float

def isfloat(string):
    try: #find if it will crash
        float(string)
    except ValueError:
        return False
    else:
        True
        
print(isfloat("max"))
print(isfloat("2.5"))

#always get strings for inputs to avoid crashing

radius_str = input("enter radius: ")
while True:
    if isfloat(radius_str):
        print("valid")
        break
    else:
        print("invalid input")
        
radius = float(radius_str)
area = pi*radius**2

#str.find

word = "computer"
x = str.find(word,"uter") #finds spot of beginning of input, -1 means not found
print("x")

userchoice = input("play again?: ")

if str.find(userchoice.lower,"y") != -1:
    print("play agian")
else:
    print("not play again")
    
#extract first word

userstring = "word_number"

find = str.find(userstring,"_")

userstring = userstring[:find]