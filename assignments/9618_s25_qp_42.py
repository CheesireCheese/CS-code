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
    popped = 0
    while popped != -1:
        popped = Pop()
        if popped == "+":
            total += int(Pop())
        elif popped == "-":
            total -= int(Pop())
        elif popped == "/":
            total /= int(Pop())
        elif popped == "*":
            total *= int(Pop())
        elif popped == "^":
            total **= int(Pop())
    return total
#fi
ReadData(input("input file name "))
total = Calculate()
print(total)

#2a
class NewRecord():
    def __init__(self, key, item1, item2):
        self.key = key
        self.item1 = item1
        self.item2 = item2
#bi
global HashTable, Spare
HashTable = [None] * 200    #1d array of integer
Spare = [None] * 100        #1d array of integer
#bii
def Initialise():
    for i in range(200):
        HashTable[i] = NewRecord(-1, -1, -1)
    for i in range(100):
        Spare[i] = NewRecord(-1, -1, -1)
#c
def CalculateHash(key):
    return key % 200
#d
def InsertIntoHash(record):
    if HashTable.key[CalculateHash(record.key)] == -1:
        HashTable.key[CalculateHash(record.item1)]


#3