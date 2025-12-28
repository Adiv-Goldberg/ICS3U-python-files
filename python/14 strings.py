

word = "computer"
"""
each character in a string has an index/location ranging from 0-->(n-1) where n is the length of string
above "c" would have an index of 0
"""
print(word[0]) #prints c 1st letter
print(word[2]) # prints m 3rd letter
print(word[-1]) # prints r last letter
#these are substrings

print(word[:3]) #prints all letter from 0-3  icluding 0 and not including 3
print(word[-3:]) #gives last 3
print(word[3:6]) #prtins middle letters "put"

print(len(word)) #tells you how many characters are in string


# add "-" to front and back
word = "-" + word + "-"
print(word)

#change first "-" to "A"

word = "A" + word[1:]
print(word)


word = "123defghi"
word = word[:-3] + "789" #switches last 3 to 789
print(word)

#change middle 3 to 456

word = word[:2] + "456" + word[-3:]
print(word)

word = "123"

print(str.isdigit(word)) #boolean


num = input("enter a number 1-10: ")
if str.isdigit(num):
    print("thats a number")
else:
    print("thats not a number")
