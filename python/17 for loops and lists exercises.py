import random

def sum_list(list1):
    sum = 0
    for i in range(0,len(list1)):
        sum += list1[i]
    return sum


#1
sss = []
num_list = []

sss.append(int(input("enter the start number: ")))
sss.append(int(input("enter the stop number: ")))
sss.append(int(input("enter the step number: ")))

for i in range(sss[0],sss[1]+1,sss[2]):
    num_list.append(i)
    
print(*num_list,sep = "")
    
#2

p_squares = []

s_num = int(input("up to what number would you to see the square of: "))
for i in range(1, s_num + 1):
    p_squares.append(i**2)
print(p_squares)

#3
my_list = []
my_string = ""

for i in range(7,1000,7):
    if i % 5 != 0:
        my_list.append(i)

for i in range(0,len(my_list)):
        my_string += str(my_list[i]) + " "
        if i % 10 == 0:
            print(my_string)
            my_string = ""


#4
rand_list = []

for i in range(0,100):
    rand_list.append(random.randint(1,10))
print("the sum of the list is", sum_list(rand_list))

#5
roll_list = []
roll_count = [0,0,0,0,0,0]
roll_string = ""

for i in range(0,20):
    roll = random.randint(1,6)
    roll_list.append(roll)
    roll_count[roll-1] += 1
    roll_string += str(roll_list[i])
    if i != len(roll_list) - 1:
        roll_string += " | "
print(roll_string)

print("you rolled", roll_count[0] ,"1s. ")
print("you rolled", roll_count[1] ,"2s. ")
print("you rolled", roll_count[2] ,"3s. ")
print("you rolled", roll_count[3] ,"4s. ")
print("you rolled", roll_count[4] ,"5s. ")
print("you rolled", roll_count[5] ,"6s. ")

#6
fact_num = int(input("enter a number to factorial: "))
fact_ans = 1
fact_eq = ""
for i in range(1,fact_num + 1):
    fact_ans *= i
    fact_eq += str(fact_num - i + 1)
    if i != fact_num:
        fact_eq += " * "
print(fact_eq, "=", fact_ans)