class Solution(object):
    def middleLL(self, head):
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next  #move one step
            fast = fast.next.next  #move two steps
        return slow
class Node(object):
    def __init__(self, val):
        self.val = val
        self.next = None
a = Node(1)
a.next = Node(2)
a.next.next = Node(3)
a.next.next.next = Node(4) #moving
a.next.next.next.next = Node(5)
print(Solution().middleLL(a).val)
