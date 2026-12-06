class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def removeElements(self, head, val):
        dummy = ListNode(0)
        dummy.next = head
        curr = dummy
        while curr.next:
            if curr.next.val == val:
                curr.next = curr.next.next  #skip matching node
            else:
                curr = curr.next
        return dummy.next
head = ListNode(1, ListNode(2, ListNode(6, ListNode(3, ListNode(6)))))
head = Solution().removeElements(head, 6)
while head:
    print(head.val, end=" ")
    head = head.next
