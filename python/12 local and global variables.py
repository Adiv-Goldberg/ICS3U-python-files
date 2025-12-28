def getbill():
    cost = 8 #cost is a local variable
    print("the cost is", cost)
    
    
cost = 5 #cost is a global variable

getbill()

print("the cost is", cost)





# use global var in function

def gettax ():
    print("the tax is ", tax)
    
 
tax = 25
gettax()


def three ():
    global val
    val = int(input("new value: "))
    
val = 10
print("the value is", val)
three()
print("new value is", val)