"""
Author:Adiv
Date: 2024-12-10
Program:
functions to find
sum
average
range (max-min)
evens and odds
of a 25 random integer (0-100) list
"""

import random

#functions

#find sum of a list with a loop
def getlistsum(list1):
    i = len(list1)
    sum = 0

    while i > 0:
        i -= 1
        sum += list1[i]
    return sum

#find average of a list with sum and len
def getlistaverage(list1):
    return getlistsum(list1) / len(list1)

#find range (max - min) of a list with a loop
def getlistrange(list1):
    min = list1[0]
    max = list1[0]
    i = len(list1)
    while i > 1:
        i -= 1
        if list1[i] > max:
            max = list1[i]
        if list1[i] < min:
            min = list1[i]
    return max - min

#find count of evens (first index) and odds (last index) using a loop and %
def getlistevenoddcount(list1):
    even_odd = [0,0]
    i = len(list1)
    while i > 0:
        i -= 1
        if list1[i] % 2 == 0:
            even_odd[0] += 1
        else:
            even_odd[1] += 1
    return even_odd

#main

#declare list
my_list = []

#declare counter
i = 25

#generate list with loop
while i > 0:
    i -= 1
    my_list.append(random.randint(0,100))

#print list
print(my_list)
#print average of list
print("the average of the list is", getlistaverage(my_list))
#print sum of list
print("the sum of the list is", getlistsum(my_list))
#print range (max-min) of list
print("the range of the list (max - min) is", getlistrange(my_list))
#print count of evens than odds of list
print("there are", getlistevenoddcount(my_list)[0], "evens and", getlistevenoddcount(my_list)[1], "odds in the list.")