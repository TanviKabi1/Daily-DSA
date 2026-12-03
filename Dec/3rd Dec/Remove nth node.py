class Solution(object):
    def removeNth(self, head, n):
        dummy = Node(0)
        dummy.next = head
        slow = dummy
        fast = dummy
        for i in range(n + 1):
            fast = fast.next  #create n+1 gap
        while fast:
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next  #skip target node
        return dummy.next
class Node(object):
    def __init__(self, val):
        self.val = val
        self.next = None
a = Node(1)
a.next = Node(2)
a.next.next = Node(3)
a.next.next.next = Node(4)
a.next.next.next.next = Node(5)
head = Solution().removeNth(a, 2)
while head:
    print(head.val, end=" ")
    head = head.next
