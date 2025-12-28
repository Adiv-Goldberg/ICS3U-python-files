
#1
num = 0
while True:
    num = input("enter a number 1-10: ")
    if str.isdigit(num):
        break
    else:
        print("thats not a number")
        
#2

val_1 = input("enter anything: ")
val_2 = input("enter anything: ")

if str.isdigit(val_1 + val_2):
    print("thats a number")
else:
    print("thats not a number")
    
#3

val = input("input a string that is three letters followed by three numbers, ex: abc123: ")
num = input("enter a 3 digit number: ")
new_val = val[:3] + num
print(new_val)

if str.isdigit(new_val):
    print("a-ok")
else:
    print("done wrong")
    
###################################

#1

val_1 = input("enter anything: ")
val_2 = input("enter anything: ")
new_val = len(val_1 + val_2)
print("the length of the 2 strings together is", new_val)

#2/3

val = ""

while True:
    val = input("enter a 5 character string: ")
    val_len = len(val)
    if val_len != 5:
        print("error")
    else:
        break
    
#4

val = ""

while True:
    val = input("enter a 4 digit number: ")
    val_len = len(val)
    if val_len == 4 and str.isdigit(val):
        break
    else:
        print("error")
        
#5

val = input("enter anything: ")
val_mod = len(val) % 2

if val_mod == 0:
    print("you string has an even number of characters")
else:
        print("you string has an odd number of characters")

#6

#5

val = input("enter anything: ")
val_mod = len(val) % 2

if val_mod != 0:
        val += " "
        
print(val)
