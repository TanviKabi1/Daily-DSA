class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def deleteDuplicates(self, head):
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy
        curr = head
        while curr:
            if curr.next and curr.val == curr.next.val:
                value = curr.val
                while curr and curr.val == value:
                    curr = curr.next  #skip all duplicates
                prev.next = curr
            else:
                prev = curr
                curr = curr.next
        return dummy.next
head = ListNode(1, ListNode(2, ListNode(3, ListNode(3, ListNode(4, ListNode(4, ListNode(5)))))))
head = Solution().deleteDuplicates(head)
while head:
    print(head.val, end=" ")
    head = head.next
