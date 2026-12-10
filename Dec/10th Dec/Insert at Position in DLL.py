def insertAtPosition(head, value, position):
    new_node = Node(value) #create a new node with the given value

    if position == 0:
        new_node.next = head #make the new node point to the current first node
        if head:
            head.prev = new_node #make the old first node point back to the new node
        return new_node #new node becomes the first node

    curr = head
    for i in range(position - 1):
        if curr is None:
            return head #position is outside the list
        curr = curr.next #move to the next node

    if curr is None:
        return head

    new_node.next = curr.next #make the new node point to the next node
    new_node.prev = curr #make the new node point back to the previous node

    if curr.next:
        curr.next.prev = new_node #make the next node point back to the new node

    curr.next = new_node #make the previous node point to the new node

    return head
