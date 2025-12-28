current = 1
num1 = 0
num2 = 0

while current < 50:
    print(current)
    num2 = num1
    num1 = current
    current = num1 + num2
    
    
userNum = 0
 
while True:
    userNum = int(input("enter an even number: "))
    if userNum % 2 == 0:
        break
    else:
        print("try again")
        
        
####################################################################################################

def rolldie(n):
    import random
    return random.randint(1,n)

sides = 1
rounds = 0
while True:
    round += 1
    print("round:", rounds)
    sides = int(input("enter how many sides for die. or 0 to exit: "))
    if sides == 0:
        break
    else:
        print(rolldie(sides))