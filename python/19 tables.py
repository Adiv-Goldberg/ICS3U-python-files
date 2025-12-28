import random

def print_table(table1):
    for r in range(len(table1)):
        t_line = ""
        for c in table1[r]:
            t_line += str(c) + " "
        print(t_line)

table = []
rows = 5
cols = 8

for r in range(rows):
    table.append([])       
    for c in range(cols):
        table[r].append(0)


print_table(table)
print()
    
############################    
table = [[0 for _ in range(cols)] for _ in range(rows)] 

for i in table:
    print(*i)
print()
############################



for r in range(rows):
    table[r] = []       
    for c in range(cols):
        table[r].append(str(5))

print_table(table)
print()

num = random.randint(1,9)

for c in range(cols):
    table[0][c] = num

print_table(table)
