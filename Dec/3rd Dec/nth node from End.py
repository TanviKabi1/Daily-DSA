class Solution(object):
    def nthEnd(self, head, n):
        slow = head
        fast = head
        for i in range(n):
            if not fast:
                return None
            fast = fast.next  #move fast n steps
        while fast:
            slow = slow.next  #move one step
            fast = fast.next
        return slow
class Node(object):
    def __init__(self, val):
        self.val = val
        self.next = None
a = Node(1)
a.next = Node(2)
a.next.next = Node(3)
a.next.next.next = Node(4)
a.next.next.next.next = Node(5)
ans = Solution().nthEnd(a, 2)
print(ans.val if ans else None)
