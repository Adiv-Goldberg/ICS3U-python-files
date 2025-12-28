

# functions

def leafscheer(): #meathod to cheer on leafs
    print("go leafs go")
    print("go leafs go")
    print("go leafs go")

#better version

def cheer(team): #cheers on any team #team is the paramater
    print("go", team, "go")
    #team is a r local variable (only works within function)

#calculatr perimiter of Rectangle

def Cperi(L,W):
    Cperi = 2*(L+W)
    print("The perimeter is:", Cperi)



# main code

cheer("Jays") #jays is argument

# fav_team = input("whatb is your favourite team: ")
# cheer(fav_team)

# get length and with 

length = float(input("what is the length of a rectangle: "))
width = float(input("what is the width of a rectangle: "))

Cperi(length,width)