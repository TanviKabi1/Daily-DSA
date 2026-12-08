class Node:
    def __init__(self, data):
        self.data = data  #stores the node's value
        self.prev = None  #points to the previous node
        self.next = None  #points to the next node
class DoublyLinkedList:
    def __init__(self):
        self.head = None  #points to the first node
        self.tail = None  #points to the last node
    def insertAtTail(self, data):
        new_node = Node(data)  #create a new node
        if self.head is None:  #if list is empty
            self.head = new_node
            self.tail = new_node
            return
        self.tail.next = new_node  #old tail points to new node
        new_node.prev = self.tail  #new node points back to old tail
        self.tail = new_node  #update tail
    def display(self):
        curr = self.head
        while curr:
            print(curr.data, end=" <-> ")
            curr = curr.next
        print("None")
dll = DoublyLinkedList()
dll.insertAtTail(10)
dll.insertAtTail(20)
dll.display()
