def deleteNode(node):
    if node is None or node.next is None:
        return #we cannot delete the last node using this method

    next_node = node.next #store the next node before changing anything

    node.val = next_node.val #copy the next node's value into the current node
    node.next = next_node.next #make the current node skip the next node

    if next_node.next:
        next_node.next.prev = node #make the following node point back to the current node
