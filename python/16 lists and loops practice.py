import random

def int_input(input_text):
    inp = input(input_text)
    while inp.isdigit() == False:
        print("invalid input. ")
        inp = input(input_text)
    return int(inp)
        

def adtolist():
    my_list.append(random.randint(1,10))
    
def sum_list(list1):
    i = len(list1)
    sum = 0

    while i > 0:
        i -= 1
        sum += list1[i]
    return sum

def average_list(list1):
    return sum_list(list1) / len(list1)
    
    
#3/4/7
my_list = []

while True:
    score_inp = input("do you want to add a random number to the list (y) or quit (n): ")
    if score_inp not in ["y","n"]:
        print("input invalid. ")
    else:
        if score_inp == "n":
            break
        else:
            adtolist()
            print(my_list)
            
print(sum_list(my_list))
print(round(average_list(my_list),2))
            
# 5 abc
my_list = []
i = 1

while i <= 5:
    score_inp = int_input(f"{i}: enter a number: ")
    score_inp = int(score_inp)
    my_list.append(score_inp)
    i += 1

while True:
    change = input(f" here is your list {my_list} would you like to change anything (y/n): ")

    if change == "y":
        place = int_input("at what index would you like to replace it. ")
        while place not in range(0,5):
            print("invalid input")
            place = int_input("at what index would you like to replace it. ")
    else:
        break
            
    what = int_input("what would you like to replace it with: ")
    my_list[place] = what
    print(my_list)
    
    
#6 ab

my_list = []
i = 10

while i > 0:
    adtolist()
    i -= 1
    
print(my_list)

sorted_scores = sorted(my_list)

print(f"sorted list {sorted_scores}")

min_max = [sorted_scores[0],sorted_scores[-1]]

print(f"the min is {min_max[0]} and the max is {min_max[-1]}")

#8

