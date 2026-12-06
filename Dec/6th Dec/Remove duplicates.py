class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def deleteDuplicates(self, head):
        curr = head
        while curr and curr.next:
            if curr.val == curr.next.val:
                curr.next = curr.next.next  #skip duplicate
            else:
                curr = curr.next
        return head
head = ListNode(1, ListNode(1, ListNode(2, ListNode(3, ListNode(3)))))
head = Solution().deleteDuplicates(head)
while head:
    print(head.val, end=" ")
    head = head.next
