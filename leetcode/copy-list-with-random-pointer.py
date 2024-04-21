from typing import Optional


class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random


class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        def getLength(n: 'Optional[Node]') -> int:
            cnt = 0
            while n != None:
                n = n.next
                cnt += 1
            return cnt
        length = getLength(head)
        if head == None:
            return None
        new_nodes = []
        new_head = Node(head.val)
        new_nodes.append(new_head)
        new_pointer = new_head
        original_pointer = head.next
        while original_pointer != None:
            new_node = Node(original_pointer.val)
            new_pointer.next = new_node
            original_pointer = original_pointer.next
            new_pointer = new_pointer.next
            new_nodes.append(new_pointer)
        original_pointer = head
        new_pointer = new_head
        while original_pointer != None:
            if original_pointer.random != None:
                new_pointer.random = new_nodes[length -
                                               getLength(original_pointer.random)]
            original_pointer = original_pointer.next
            new_pointer = new_pointer.next

        return new_head
