
#examples 
rows = 5
columns = 5
for r in range (0, rows):
    string = "" # make an empty string for the row
    for c in range (0, columns):
        if c!=2:
            string += "X" # add an "x" for each column moving right
        else:
            string +="0" #add "o" for middle column #print the whole row
    print(string)
    

rows = 5
columns = 5
for r in range (0, rows):
    string = "" # make an empty string for the row
    for c in range (0, columns):
        if c!=2:
            string += str(r)
    print(string)
    
print()

#1
rows = 5
columns = 5
for r in range(rows):
    string = ""
    for c in range(columns):
        string += str(c)
    print(string)
    
print()
#2
rows = 5
columns = 5
for r in range(rows):
    string = ""
    for c in range(columns):
        string += "*"
    print(string)
    
print()
#3
rows = 5
columns = 5
for r in range(rows):
    string = ""
    for c in range(columns):
        if c == r:
            string += str(c+1)
        else:
            string += "*"
    print(string)
    
print()
#4
rows = 5
columns = 5
for r in range(rows):
    string = ""
    for c in range(columns):
        if r % 2 == 0:
            string += "E"
        else:
            string += "O"
    print(string)
    
print()
#5
rows = 5
columns = 5
for r in range(rows):
    string = ""
    for c in range(columns):
        if c % 2 == 0:
            string += "E"
        else:
            string += "O"
    print(string)
 
print()   
#6
rows = 5
for i in range(rows):
    print(str(i) * (i+1))
    
print()
#7
rows = 5
for i in range(rows):
    print(str(5-i) * (i+1))
