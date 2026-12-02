class Solution(object):
    def printReverse(self, head):
        if not head:
            return

        self.printReverse(head.next) #reach last node first
        print(head.val,end=" ") #print while returning

class Node(object):
    def __init__(self,val):
        self.val=val
        self.next=None

a=Node(1)
a.next=Node(2)
a.next.next=Node(3)
a.next.next.next=Node(4)

Solution().printReverse(a)
