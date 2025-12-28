
import random


def addscore():
    test_scores.append(random.randint(1,10))


test_scores = []
i = 5
while i > 0:
    addscore()
    i -= 1

print(test_scores)

""" 

scores = [] #decalring an empty list

new_score = int(input("enter a score: "))

scores.append(new_score)

"""
scores = []

while True:
    new_score = int(input("enter a score (negative number to quit): "))
    
    if new_score < 0:
        break
    scores.append(new_score)
print(scores)


#v2 crash proof tests

num_test = 1
test_scores = []

while True:
    test_inp = input(f"enter test score {num_test} or (q) to quit: ")
    
    if test_inp.isdigit():
        test_inp = int(test_inp)
        test_scores.append(test_inp)
        num_test += 1
        print(f"scores: {test_scores}")
    elif test_inp == "q":
        break
    else:
        print("invalid input. ")
    
    
