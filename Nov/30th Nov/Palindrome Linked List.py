class Solution(object):
    def isPalindrome(self, head):
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next  #find middle
            fast = fast.next.next
        prev = None
        curr = slow
        while curr:
            nxt = curr.next  #save next
            curr.next = prev  #reverse second half
            prev = curr
            curr = nxt
        left = head
        right = prev
        while right:
            if left.val != right.val:  #compare both halves
                return False
            left = left.next
            right = right.next
        return True

#test using linked list nodes
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

a = ListNode(1, ListNode(2, ListNode(2, ListNode(1))))
print(Solution().isPalindrome(a))
