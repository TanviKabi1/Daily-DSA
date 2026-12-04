class Solution(object):
    def hasCycle(self, head):
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next  #move one step
            fast = fast.next.next  #move two steps
            if slow == fast:
                return True
        return False
class Node(object):
    def __init__(self, val):
        self.val = val
        self.next = None
a = Node(1)
a.next = Node(2)
a.next.next = Node(3)
a.next.next.next = a.next  #create cycle
print(Solution().hasCycle(a))
