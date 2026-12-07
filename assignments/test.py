class Sensor():
    def __init__(self, location, limit):
        self.__location = location  #string
        self.__limit = limit    #real
    def GetLocation(self):
        return self.__location
    def isAlert(self, reading):
        if reading > self.__limit:
            return True
        else:
            return False
mmb = Sensor("nha me may", 30)
print(mmb.GetLocation())
print(mmb.isAlert(28.5))
print(mmb.isAlert(32))