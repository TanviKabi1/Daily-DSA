class Solution(object):
    def cycleStart(self, head):
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                slow = head  #reset slow to head
                while slow != fast:
                    slow = slow.next
                    fast = fast.next  #both move one step
                return slow
        return None
class Node(object):
    def __init__(self, val):
        self.val = val
        self.next = None
a = Node(1)
a.next = Node(2)
a.next.next = Node(3)
a.next.next.next = Node(4)
a.next.next.next.next = a.next  #cycle starts at 2
ans = Solution().cycleStart(a)
print(ans.val if ans else None)
