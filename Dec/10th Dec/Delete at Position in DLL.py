def deleteAtPosition(head, position):
    if head is None:
        return None #nothing to delete if the list is empty

    curr = head

    if position == 0:
        head = head.next #move head to the second node
        if head:
            head.prev = None #the new first node has no previous node
        return head

    for i in range(position):
        if curr is None:
            return head #position is outside the list
        curr = curr.next #move to the node we want to delete

    if curr is None:
        return head

    if curr.prev:
        curr.prev.next = curr.next #make the previous node point to the next node

    if curr.next:
        curr.next.prev = curr.prev #make the next node point back to the previous node

    return head
