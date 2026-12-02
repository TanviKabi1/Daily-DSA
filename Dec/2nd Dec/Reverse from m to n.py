class Solution(object):
    def reverseMN(self, head, m, n):
        if not head or m==n:
            return head

        dummy=Node(0)
        dummy.next=head
        prev=dummy

        for i in range(m-1):
            prev=prev.next #reach node before m

        curr=prev.next

        for i in range(n-m):
            nxt=curr.next #take next node
            curr.next=nxt.next #remove it from current position
            nxt.next=prev.next #insert it at front
            prev.next=nxt

        return dummy.next

class Node(object):
    def __init__(self,val):
        self.val=val
        self.next=None

a=Node(1)
a.next=Node(2)
a.next.next=Node(3)
a.next.next.next=Node(4)
a.next.next.next.next=Node(5)

head=Solution().reverseMN(a,2,4)
while head:
    print(head.val,end=" ")
    head=head.next
