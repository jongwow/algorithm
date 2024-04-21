from typing import Optional

# Definition for singly-linked list.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEndV1(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        the_head = head
        length_of_list = 0
        while head != None:
            length_of_list += 1
            head = head.next

        target_index = length_of_list - n
        if target_index == 0:  # case: 가장 맨 앞.
            return the_head.next
        ahead_node = the_head
        cnt = 0
        while cnt != target_index - 1:
            cnt += 1
            ahead_node = ahead_node.next
        if ahead_node == None:
            return None
        if ahead_node.next == None:
            ahead_node.next = None
        else:
            ahead_node.next = ahead_node.next.next
        return the_head

    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        the_head = head
        length_of_list = 0
        hare = head
        tortoise = head
        while hare != None and hare.next != None:
            hare = hare.next.next
            tortoise = tortoise.next
            length_of_list += 1
        length_of_list *= 2
        if hare != None and hare.next == None:
            length_of_list += 1

        target_index = length_of_list - n
        if target_index == 0:  # case: 가장 맨 앞.
            return the_head.next

        if hare != None and hare.next == None:
            length_of_list -= 1
        if target_index <= length_of_list // 2:
            ahead_node = the_head
            cnt = 0
        else:
            ahead_node = tortoise
            cnt = length_of_list // 2
        # print('target_index: ', target_index)
        # print('length_of_list // 2', length_of_list // 2)
        # print(tortoise.val)
        while cnt != target_index - 1:
            cnt += 1
            ahead_node = ahead_node.next
        if ahead_node == None:
            return None
        if ahead_node.next == None:
            ahead_node.next = None
        else:
            ahead_node.next = ahead_node.next.next
        return the_head


tcs = [
    [ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5))))), 2],
    [ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5, ListNode(6)))))), 2],
    [ListNode(1), 1],
    [ListNode(1, ListNode(2)), 1],
    [ListNode(1, ListNode(2)), 2],
    [ListNode(1, ListNode(2, ListNode(3))), 2],
    [ListNode(1, ListNode(2, ListNode(3, ListNode(4)))), 2],
]

for tc in tcs:

    ret = Solution().removeNthFromEnd(tc[0], tc[1])
    h = ret
    print('==round==')
    while h != None:
        print(h.val, end=' ')
        h = h.next
    print()
