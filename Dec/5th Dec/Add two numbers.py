class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def addTwoNumbers(self, list1, list2):
        l1 = list1
        l2 = list2
        r = ListNode()
        curr = r
        carry = 0
        while l1 or l2 or carry:
            first = l1.val if l1 else 0
            second = l2.val if l2 else 0
            total = first + second + carry
            carry = total // 10  #carry to next digit
            curr.next = ListNode(total % 10)  #store last digit
            curr = curr.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return r.next
#test
list1 = ListNode(2, ListNode(4, ListNode(3)))
list2 = ListNode(5, ListNode(6, ListNode(4)))
head = Solution().addTwoNumbers(list1, list2)
while head:
    print(head.val, end=" ")
    head = head.next
