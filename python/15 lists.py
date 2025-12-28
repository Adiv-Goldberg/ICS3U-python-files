
runs = [1, 4, 6, 3, 99]
# print the whole list
print (runs)
# print the first element in the list
print (runs[0])
# print the second element
print (runs[1])
#print the last element
print (runs[-1])
# print the second last element
print (runs[-2])
#print the first three elements
print (runs[0:3])
# when you give a range like [A:B] it starts at A, but ends at B-1




myList = ["a", "b","c"]
print (myList)

# 1) add an item to the end of the list
myList.append("d")
print (myList)
#2) remove an item from a list
myList.remove ("b")
print (myList)
# 3) insert an element at a position
myList.insert (2, "b") # puts "b" at index 2 and moves the others over print (myList)
#4) change a specific list element
myList [1] = "b"
myList [2] = "c"
print (myList)
#5) find the location of an item
location = myList.index("c")
print ("c is at index", location)
#6) count the number of times an item occurs
numA = myList.count("a")
print ("there are", numA, "letter a's")
#7) sorts list in alphabetical or numerical order
newList = [4, 6, 1, 3, 2]
# save the sorted list in a new list, newListSort
newListSort = sorted(newList)
print (newListSort)
#8) gives the length of the list
listLength = len(newList)
print("the list is", listLength, "items")