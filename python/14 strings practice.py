#1

word = "diagonal"
print(word)
print(word[:4])
print(word[-4:])

#2

word = "p" + word[1:]
print(word)

word = word[:-1] + "q"
print(word)

word = "xyz" + word[3:]
print(word)

word = word[:-3] + "bit"
print(word)

#3

word = "diagonal"

word = word[-4:] + word[:-4]
print(word)

word = "diagonal"

print(word[0]+word[4]+word[1]+word[-3]+word[3])