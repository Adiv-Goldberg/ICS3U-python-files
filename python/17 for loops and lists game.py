def numinp(input_text):
    global num
    while True:
        move = input(input_text)
        if move == "r" and num == 10 or move == "l" and num == 1:
            print("invalid input")
        else:
            break
    return move
    

num = 5
line = []
for i in range(10):
        if i + 1 == num:
            line.append(str(num))
        else:
            line.append("-")

while True:
    print(*line)
    move = numinp("how do you want to move? (r/l or q to quit): ")
    if move == "q":
        break
    else:
        line[num-1] = "-"
        if move == "r":
            num += 1
            line[num-1] = str(num)
        else:
            num -= 1
            line[num-1] = str(num -1)
    
            