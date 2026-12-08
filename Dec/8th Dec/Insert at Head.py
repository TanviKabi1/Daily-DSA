class Node:
    def __init__(self, data):
        self.data = data  #stores the node's value
        self.prev = None  #points to the previous node
        self.next = None  #points to the next node
class DoublyLinkedList:
    def __init__(self):
        self.head = None  #points to the first node
        self.tail = None  #points to the last node
    def insertAtHead(self, data):
        new_node = Node(data)  #create a new node
        if self.head is None:  #if list is empty
            self.head = new_node
            self.tail = new_node  #both head and tail point to the new node
            return
        new_node.next = self.head  #new node points to old head
        self.head.prev = new_node  #old head points back to new node
        self.head = new_node  #update head
    def display(self):
        curr = self.head
        while curr:
            print(curr.data, end=" <-> ")
            curr = curr.next
        print("None")
dll = DoublyLinkedList()
dll.insertAtHead(10)
dll.insertAtHead(20)
dll.display()
