class node:
    def __init__(self, data):
        self.data = data
        self.left = -1      #int
        self.right = -1     #int
    def GetLeft(self):
        return self.left
    def GetRight(self):
        return self.right
    def GetData(self):
        return self.data
    def SetLeft(self, value):
        self.left = value
    def SetRight(self, value):
        self.right = value
    def SetData(self, value):
        self.data = value

class TreeClass():
    def __init__(self):
        self.Tree = [node(-1)] * 20
        self.FirstNode = -1
        self.NumberNode = 0
    def InsertNode(self, node):
        if self.FirstNode == -1:
            self.FirstNode += 1
            self.Tree[self.NumberNode] = node
            self.NumberNode += 1
            return True
        current = self.FirstNode
        while current is not -1:
