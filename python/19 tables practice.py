def print_table(table1):
    for r in range(len(table1)):
        t_line1 = ""
        for c in table1[r]:
            t_line1 += str(c) + " "
        print(t_line1)
    print()
        
def ttt_print_table(table2):
    for r in range(len(table2)):
        t_line2 = ""
        for c in range(len(table2[r])):
            t_line2 += str(table2[r][c])
            if c + 1 < len(table2[r]):
                t_line2 += "|"
        print(t_line2)
        if r + 1 < len(table2):
            print("-+-+-")
    print()
     
       
#1
table = []
rows = 5
cols = 5
for r in range(rows):
    table.append([])
    for c in range(cols):
        table[r].append("X")
        
print_table(table)

#2
table = []
rows = int(input("enter the number of rows: "))
cols = int(input("enter the number of cols: "))
for r in range(rows):
    table.append([])
    for c in range(cols):
        table[r].append("X")
        
print_table(table)

#3
table = []
rows = 5
cols = 5
for r in range(rows):
    table.append([])
    for c in range(cols):
        if r % 2 == 0:
            table[r].append("X")
        else:
            table[r].append("O")
        
print_table(table)

#4
table = []
rows = 5
cols = 5
for r in range(rows):
    table.append([])
    for c in range(cols):
        if c % 2 == 0:
            table[r].append("X")
        else:
            table[r].append("O")
        
print_table(table)

#5
#a
table = []
rows = 5
cols = 5
for r in range(rows):
    table.append([])
    for c in range(cols):
        if c % 2 == 0:
            table[r].append("X")
        else:
            table[r].append("O")
            
for r in range(rows):
    line = ""
    for c in range(cols):
        if c % 2 == 0:
                line += "X"
        else:
            line += "0"
        
        if c + 1 != cols:
            line += "|"
    print(line)
print()

#b
table = []
rows = 5
cols = 5
for r in range(rows):
    table.append([])
    for c in range(cols):
        if c % 2 == 0:
            table[r].append("X")
        else:
            table[r].append("O")
            
for r in range(rows):
    line = ""
    for c in range(cols):
        if (c % 2 == 0 and r % 2 == 0) or (c % 2 != 0 and r % 2 != 0):
            line += "X"
        else:
            line += "0"
        
        if c + 1 != cols:
            line += "|"
    print(line)
print()

#6
table = []
rows = 3
cols = 3
for r in range(rows):
    table.append([])
    for c in range(cols):
        table[r].append("X")

ttt_print_table(table)

while True:
    userInput = input("Do you want to change a cell? (y/n): ")
    if userInput == "y":
        colChange = int(input("Which column: "))
        rowChange = int(input("Which row: "))
        valChange = input("Enter a symbol: ")
        table[rowChange][colChange] = valChange
        print_table(table)
    else:
        break