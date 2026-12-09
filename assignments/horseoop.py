class Horse:
    def __init__(self, Name, MaxFenceHeight, PercentageSuccess):
        self.__name = Name  #string
        self.__MaxFenceHeight = int(MaxFenceHeight)  #integer
        self.__PercentageSuccess = int(PercentageSuccess)    #integer
    def GetName(self):
        return self.__name
    def GetMaxFenceHeight(self):
        return self.__MaxFenceHeight
    def Success(self, height, risk):
        if self.__MaxFenceHeight < int(height):
            return float(self.__PercentageSuccess * 0.2)
        else:
            if risk == 1:
                return self.__PercentageSuccess
            elif risk == 2:
                return self.__PercentageSuccess * 0.9
            elif risk == 3:
                 return self.__PercentageSuccess * 0.8
            elif risk == 4:
                return self.__PercentageSuccess * 0.7
            else:
                return self.__PercentageSuccess * 0.8

class Fence:
    def __init__(self, Height, Risk):
        self.__Height = Height  #integer
        self.__Risk = Risk  #integer
    def GetHeight(self):
        return self.__Height
    def GetRisk(self):
        return self.__Risk

#* main program
Horses = [] #1d array
Horses.append(Horse("Beauty", 150, 72))
Horses.append(Horse("Jet", 160, 65))
for i in Horses:
    print(i.GetName())

Course = [] #1d array of fence object
for i in range(4):
    risk = int(input("enter risk: "))
    while risk > 5 and risk < 1:
        risk = int(input("enter risk: "))    #integer
        if not 1 <= risk <= 5:
            print("invalid input")
    Course.append(Fence(input("enter height: "), risk))

for horse in Horses:
    highest = 0 #integer
    total = 0.0   #real
    fenceno = 1   #integer
    for fence in Course:
        print("The horse ", horse.GetName(), " at fence ", fenceno, " has a ", horse.Success(fence.GetHeight(), fence.GetRisk()), "%", " chance of successing")
        total += horse.Success(fence.GetHeight(), fence.GetRisk())
        fenceno += 1
    if total > highest:
        name = horse.GetName()  #string
        highest = total
print("The horse ", name, " has an average ", highest / 4, "%", " chance of jumping over all four fences")