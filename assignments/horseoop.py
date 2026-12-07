class Horse:
    def __init__(self, Name, MaxFenceHeight, PercentageSuccess):
        self.__name = Name  #string
        self.__MaxFenceHeight = MaxFenceHeight  #integer
        self.__PercentageSuccess = PercentageSuccess    #integer
    def GetName(self):
        return self.__name
    def GetMaxFenceHeight(self):
        return self.__MaxFenceHeight
    def Success(self):
        return self.__PercentageSuccess

Horses = [] #1d array
Horses.append(Horse("Beauty", 150, 72))
Horses.append(Horse("Jet", 160, 65))
for i in Horses:
    print(i.GetName())