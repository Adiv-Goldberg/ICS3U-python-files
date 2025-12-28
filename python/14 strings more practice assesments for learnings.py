""" 
header

1) 
"""

#a
num = 0
while True:
    num = input("enter a 9 digit number: ")
    if str.isdigit(num) and len(num) == 9:
        break
    else:
        print("input must be a number and 9 digits. ")

#b
num1 = num[:3]
num2 = num[3:6]
num3 = num[6:]

#c
print(num1 + num3)
     
#d
num1 = int(num1)
num2 = int(num2)
num3 = int(num3)

print(num1 + num2 + num3)


#2

sentence = input("write a sentence: ")
find_in = input("what string do you want to find within the sentence: ")
index = str.find(sentence, find_in)

if index != -1:
    #a
    print("the starting index is:", index)
    #b
    do_del = input("do you want to delete it (y/n): ")
    #c
    if do_del == "y":
        print(sentence[:index] + sentence[index + len(find_in):])
else:
    #a
    print("that is not in the sentence. ")
    #b
    do_add = input("do you want to add it (y/n): ")
    #c
    if do_add == "y":
        where = int(input("at what index would you like to add it: "))
        print(sentence[:where] + find_in + sentence[where:])
    
        