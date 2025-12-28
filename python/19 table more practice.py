""" 
1. Write a program that asks the user for the number of rows and columns and creates a table that
size of zeros.
2. Add to 1: ask the user which row they want to change and what they want to change it to. The
program will turn that entire row into the chosen symbol.
3. Add to 2: ask the user which column they want to change and the symbol. The program will that
entire column into the chosen symbol.
4. Put components 2 and 3 into a while loop so they can enter “r” or “c” to change a row or
column, then a number of the row/column, then a symbol to change it to.
5. Write a program, similar to mine above, but instead of allowing the user to change any cell, it
should generate a random row and column and change that cell to “A” until the user decides to
quit. For example, they can hit enter to change a random cell to A, or “q” to quit. If the cell is
already an “A” it should change it back to “0”.
6. Modify the previous program: instead of having the random generation in the main code, make
a separate function, changecell(). Inside the function you should generate the random row and
column and change the cell. The main code should call on the function.
"""
import random


def print_table(table1):
    for r in range(len(table1)):
        t_line1 = ""
        for c in table1[r]:
            t_line1 += str(c) + " "
        print(t_line1)
    print()

#1
table = []
rows = int(input("enter the number of rows: "))
cols = int(input("enter the number of cols: "))
for r in range(rows):
    table.append([])
    for c in range(cols):
        table[r].append("0")
        
print_table(table)

#2

row_change = int(input("what row do you want to change: "))
val = input("what char to change it to: ")

for c in range(cols):
    table[row_change][c] = val

print_table(table)

#3

col_change = int(input("what col do you want to change: "))
val = input("what char to change it to: ")

for r in range(rows):
    table[r][col_change] = val

print_table(table)

#4 

while True:
    do_change = input("Do you want to change a cell? (y/n): ")
    if do_change == "y":
        col_change = int(input("col: "))
        row_change = int(input("row: "))
        val = input("Enter a symbol: ")
        table[row_change][col_change] = val
        print_table(table)
    else:
        break
    
#5

while True:
    do_change = input("Do you want to change a cell? (y/n): ")
    if do_change == "y":
        table[random.randint(0,rows-1)][random.randint(0,cols-1)] = "A"
        print_table(table)
    else:
        break
    
#6

def change_cell(table2):
    table2[random.randint(0,len(table2)-1)][random.randint(0,len(table2[0])-1)] = "A"
    print_table(table)
    
while True:
    do_change = input("Do you want to change a cell? (y/n): ")
    if do_change == "y":
        change_cell(table)
    else:
        break