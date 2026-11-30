#a
global Stack, TopOfStack
Stack = [str(-1)] * 20  #1d array of string
TopOfStack = -1         #integer
#b
def Push(string):
    global Stack, TopOfStack
    if TopOfStack == 19:
        return -1
    else:
        TopOfStack += 1
        Stack[TopOfStack] = string
        return 1
#c
def Pop():
    global TopOfStack, Stack
    if TopOfStack == -1:
        return -1
    else:
        item = Stack[TopOfStack]    #string
        TopOfStack -= 1
        return item
#d
def ReadData(filename):
    try:
        with open(filename, "r") as file:
            for line in file:
                if Push(line.strip("\n")) == -1:
                    print("stack is full")
                    return
    except:
        print("error")
#e
def Calculate():
    total = int(Pop())
    while Pop() != -1:
        if Pop() == "+":
            total += int(Pop())
        elif Pop() == "-":
            total -= int(Pop())
        elif Pop() == "/":
            total /= int(Pop())
        elif Pop() == "*":
            total *= int(Pop())
    return total
#fi
ReadData(input("input file name "))
total = Calculate()
print(total)