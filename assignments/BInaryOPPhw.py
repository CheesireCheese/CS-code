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
    def InsertNode(self, NewNode):
        if self.NumberNode > 19:
            return False
        if self.FirstNode == -1:
            self.FirstNode = 0
            self.Tree[self.NumberNode] = NewNode
            self.NumberNode += 1
            return True
        current = self.FirstNode
        while current is not -1:
            if NewNode.data >= self.Tree[current].GetData():
                previous = current
                current = self.Tree[current].GetRight()
            else:
                previous = current
                current = self.Tree[current].GetLeft()
        if NewNode.data >= self.Tree[previous].GetData():
            self.Tree[previous].SetRight(self.NumberNode)
        else:
            self.Tree[previous].SetLeft(self.NumberNode)
        self.Tree[self.NumberNode] = NewNode
        self.NumberNode += 1

    def OutputTree(self):
        if self.NumberNode == 0:
            print("no nodes")
        for i in range(self.NumberNode):
            print(self.Tree[i].GetLeft(), self.Tree[i].GetData(), self.Tree[i].GetRight())

#main program
TheTree = TreeClass()
TheTree.InsertNode(node(10))
TheTree.InsertNode(node(11))
TheTree.InsertNode(node(5))
TheTree.InsertNode(node(1))
TheTree.InsertNode(node(20))
TheTree.InsertNode(node(7))
TheTree.InsertNode(node(15))
TheTree.OutputTree()

#3a
NumberArray = [100], [85], [644], [22], [15], [8], [1]