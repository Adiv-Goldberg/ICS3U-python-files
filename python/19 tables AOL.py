""" 
Author:Adiv
Date: 2025-01-24
Program:
Part A
1) Generate a random number of rows and columns, each between 4-8
2) Create a table that size filled with random letters. You can use random.choice and use the letters “A”, “B”, “C”, “D”, “E”
3) Output the table using our “printTable” method from class
4) Generate a random row to change and a new random letter. Change that entire row to that letter and output the table
5) Generate a random column to change and a new random letter. Change that entire column to that letter and output the table
6) Put (4) in a method and call that method 3 times from your main code
7) Generate a random letter and change the diagonal from the top left down to the right (if the rows and columns are different values, it wont go exactly to the bottom right)
8) Generate a random EVEN row number. Use a while loop that keeps looping until the row is even. Change that row to “$” and output the table.

Part B
program that creates a 5 x 5 list of “0”. The “player” will begin at location (0,0). You will
need variables to store the row and column of the player. Each time you draw the table, if the
cell is where the player is, draw a “G”. Otherwise, draw an “O”. The user can input
“u”,”d”,”l”,”r” to move up, down, left, or right (or “q” to quit). Put it in a loop so the user can
keep moving the player. 
"""
import random

#functions
def print_table(table1):
    # takes a tabel that is stored in a list and prints it on the screen in a table format
    for r in range(len(table1)):
        t_line1 = ""
        for c in table1[r]:
            t_line1 += str(c) + " "
        print(t_line1)
    print()

def change_row():
    # with the global variable "table" it takes a random row and changes all of its cells to a rand letter generating withing the function
    r_row = random.randint(0,len(table)-1)
    r_letter = random.choice(["A", "B", "C", "D", "E"])

    for c in range(len(table[0])):
        table[r_row][c] = r_letter
    print_table(table)

#main
# Part A

#1 define table size
rows = random.randint(4,8)
cols = random.randint(4,8)

#2 store table with random letters
table = []
for r in range(rows):
    table.append([])
    for c in range(cols):
        table[r].append(str(random.choice(["A", "B", "C", "D", "E"])))

#3 prints table with function
print_table(table)

#4 chnages random row to random letter
rand_row = random.randint(0,rows-1)
rand_letter = random.choice(["A", "B", "C", "D", "E"])

for c in range(cols):
    table[rand_row][c] = rand_letter
print_table(table)

#5 chnages random col to random letter
rand_col = random.randint(0,cols-1)
rand_letter = random.choice(["A", "B", "C", "D", "E"])

for r in range(rows):
    table[r][rand_col] = rand_letter
print_table(table)

#6 changes random row to random letter with function
for _ in range(3):
    change_row()

#7 changes diagonal from left to right with a random letter
rand_letter = random.choice(["A", "B", "C", "D", "E"])
for i in range(min(rows,cols)):
    table[i][i] = rand_letter
print_table(table)

#8 changes random even row to $
rand_even_row = random.randrange(0, rows, 2)
for c in range(cols):
    table[rand_even_row][c] = "$"
print_table(table)

# Part B
# generates 5 x 5 table of 0s
rows = 5
cols = 5
table = []
for r in range(rows):
    table.append([])
    for c in range(cols):
        table[r].append("0")

#player location
loc_rc = [0,0]

#while loop for player movement
while True:
    # puts g on players spot
    table[loc_rc[0]][loc_rc[1]] = "G"
    
    print_table(table)

    #player choses move
    while True:
        move = input("enter a move (u,d,l,r) or (q) to quit: ")
        if move not in ["u","d","l","r","q"]:
            print("invalid move")
        else:
            break
    #sets previous position back to 0   
    table[loc_rc[0]][loc_rc[1]] = "0"

    #moves player
    if move == "q":
        break
    elif move == "u":
        loc_rc[0] = (loc_rc[0] - 1) % rows # "% rows" will keep it from going out of the index range (-rows to rows)
    elif move == "d":
        loc_rc[0] = (loc_rc[0] + 1) % rows
    elif move == "r":
        loc_rc[1] = (loc_rc[1]+ 1) % cols
    else:
        loc_rc[1] = (loc_rc[1] - 1) % cols
        
        