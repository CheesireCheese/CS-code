class node:
    def __init__(self, data):
        self.data = data
        self.next = None    #none is equvalent to a null pointer, next is for the pointer

def add_front(head, value):
    new_node = node(value)
    new_node.next = head
    return new_node

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new_node = node(value)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def delete(self, target):
        if self.head is None:   #check if the list is empty
            return False
        if self.head.data == target:    #if the deleted target is the first item
            self.head = self.head.next
            return True
        previouse = self.head
        current = self.head.next
        while current is not None:  #traverse the list
            if current.data == target:
                previouse.next = current.next   #delete the object
                return True
            previouse = current
            current = current.next
        return False

    def contains(self, target):
        current = self.head
        while current is not None:
            if current.data == target:
                return True
            current = current.next
        return False

    def display(self):
        current = self.head
        while current is not None:
            print(current.data)
            current = current.next


my_list = LinkedList()
my_list.append(12)
my_list.append(7)
my_list.append(19)
print(my_list.contains(7))
print(my_list.contains(21))
my_list.display()
my_list.delete(12)
my_list.display()