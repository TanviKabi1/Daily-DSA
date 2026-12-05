class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def mergeTwoLists(self, list1, list2):
        l1 = list1
        l2 = list2
        r = ListNode()
        curr = r
        while l1 and l2:
            v1 = l1.val
            v2 = l2.val
            if v1 < v2:
                curr.next = l1  #attach smaller node
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next
            curr = curr.next
        if l1:
            curr.next = l1  #attach remaining nodes
        else:
            curr.next = l2
        return r.next
#test
list1 = ListNode(1, ListNode(3, ListNode(5)))
list2 = ListNode(2, ListNode(4, ListNode(6)))
head = Solution().mergeTwoLists(list1, list2)
while head:
    print(head.val, end=" ")
    head = head.next
