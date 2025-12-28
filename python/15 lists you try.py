
#6 number list
nums6 = [4,5,3,5,6,7]

#1
print(nums6)

#2
print(nums6[:3])

#3
print(nums6[-1])

#4
print(nums6[-3:])

#5
print(nums6[2])

#############################

#1
nums5 = [6,47,4,7,8]

#2
new_list = sorted(nums5)
print(new_list)

#3
#list.remove(x): x not in list

#4
#'x' is not in list

#5
print(nums5.remove(7))

#6
print(nums5.index(6))

#7
nums5[2] = "q"

#8
nums5[-1] = "z"

#9
print(len(nums5))

#10
nums5.append(33)

#11
nums5.insert(2,55)