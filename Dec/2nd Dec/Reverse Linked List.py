class Solution(object):
    def reverseLL(self, head):
        prev=None
        curr=head

        while curr:
            nxt=curr.next #save next node
            curr.next=prev #reverse link
            prev=curr
            curr=nxt

        return prev #new head

class Node(object):
    def __init__(self,val):
        self.val=val
        self.next=None

a=Node(1)
a.next=Node(2)
a.next.next=Node(3)
a.next.next.next=Node(4)

head=Solution().reverseLL(a)
while head:
    print(head.val,end=" ")
    head=head.next
