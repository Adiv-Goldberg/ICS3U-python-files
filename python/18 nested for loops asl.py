""" 
Author:Adiv
Date: 2025-01-16
Program:
1) a 10x10 table of random coin flips (H/T) with results printed on each row and the end
2) a 9 row pyramid where each cells number increases by 1 and each rows cell count increases by 1
"""
import random

#1
rows = 10
columns = 10
total_stats = [0,0]
row_stats = [0,0]

for r in range(rows):
    string = ""
    for c in range(columns):
        string += random.choice(["H","T"]) + " "
    row_stats = [string.count("H"),string.count("T")]
    total_stats[0] += row_stats[0]
    total_stats[1] += row_stats[1]
    string += "| " + str(row_stats[0]) + " heads, " + str(row_stats[1]) + " tails."
    print(string)
print("Total heads: " + str(total_stats[0]))
print("Total tails: " + str(total_stats[1]))

#2
rows = 9
num = 0
for r in range(rows):
    string = ""
    for c in range(r+1):
        num +=1
        string += str(num) + " "
        if num < 10:
            string += " "
    print(string)