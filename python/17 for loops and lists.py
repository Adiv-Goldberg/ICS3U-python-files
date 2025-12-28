
import random


my_list = []
for i in range(0,10):
    my_list.append(0)
print(my_list)


for i in range(0,len(my_list)):
    my_list[i] = i+1
print(my_list)

my_string = ""
for i in range(0,len(my_list)):
    my_string += str(my_list[i]) + " "
print(my_string)

#coin flipping promgram

num_flips = input("how many flips do you want to make: ")
while num_flips.isdigit() == False:
    print("invalid input")
    num_flips = input("how many flips do you want to make: ")
num_flips = int(num_flips)

results = [0,0]

flip = []

for i in range(0,num_flips):
    flip.append(random.choice(["Heads","Tails"]))
    if flip[i] == "Heads":
        results[0] += 1
    else:
        results[1] += 1

flip_output = "flips: "
for i in range(0,len(flip)):
    flip_output += flip[i]
    if i != len(flip) - 1:
        flip_output += ", "
print(flip_output)

print(f"there were {results[0]} heads and {results[1]} tails.")
print(f"the percentage of heads is {round((results[0]/(results[0]+results[1]))*100,2)}%.")