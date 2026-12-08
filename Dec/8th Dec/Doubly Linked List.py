class Node:
    def __init__(self, data):
        self.data = data  #stores the node's value
        self.prev = None  #points to the previous node
        self.next = None  #points to the next node
class DoublyLinkedList:
    def __init__(self):
        self.head = None  #points to the first node
        self.tail = None  #points to the last node
    def display(self):
        curr = self.head  #start from the first node
        while curr:
            print(curr.data, end=" <-> ")  #print current node's value
            curr = curr.next  #move to the next node
        print("None")
dll = DoublyLinkedList()
dll.display()
