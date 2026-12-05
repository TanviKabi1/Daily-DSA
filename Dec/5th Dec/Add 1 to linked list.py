class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def addOne(self, head):
        dummy = ListNode(0)
        dummy.next = head
        last = dummy
        curr = head
        while curr:
            if curr.val != 9:
                last = curr  #remember last non-nine
            curr = curr.next
        last.val += 1  #add one
        curr = last.next
        while curr:
            curr.val = 0  #reset trailing nines
            curr = curr.next
        return dummy if dummy.val == 1 else head
#test
head = ListNode(1, ListNode(2, ListNode(9)))
head = Solution().addOne(head)
while head:
    print(head.val, end=" ")
    head = head.next
