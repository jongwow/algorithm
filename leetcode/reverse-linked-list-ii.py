from typing import Optional
from collections import deque
# Definition for singly-linked list.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        if head is None:
            return None
        queue = deque()
        stack = []
        cursor = head
        cnt = 1
        while cnt < left:
            queue.append(cursor.val)
            cnt += 1
            cursor = cursor.next
        while cnt <= right:
            stack.append(cursor.val)
            cnt += 1
            cursor = cursor.next
        while len(stack) != 0:
            val = stack.pop()
            queue.append(val)
        while cursor != None:
            queue.append(cursor.val)
            cnt += 1
            cursor = cursor.next
        new_head = ListNode(0)
        new_cursor = new_head
        while len(queue) != 0:
            val = queue.popleft()
            new_cursor.next = ListNode(val)
            new_cursor = new_cursor.next
        return new_head.next

    def reverseBetweenV1(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        if head is None:
            return None
        if left == right:
            return head
        queue = deque()
        cnt = 0
        cursor = head
        new_head = ListNode(head.val)
        new_cursor = new_head
        while cursor != None:
            new_cursor.next = ListNode(cursor.val)
            if cnt == left-1:
                while cnt < right:
                    queue.append(cursor.val)
                    cursor = cursor.next
                    cnt += 1
                print('queue=', queue)
                # new_cursor = new_cursor.next
                while len(queue) != 0:
                    val = queue.pop()
                    new_cursor.next = ListNode(val)
                    new_cursor = new_cursor.next

            else:
                cursor = cursor.next
                new_cursor = new_cursor.next
                cnt += 1
        # if left
        # stack 쌓기.
        # until right
        return new_head.next


tcs = [
    [ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5))))), 2, 4],
    [ListNode(5), 1, 1]
]


def printNode(h):
    while h != None:
        print(h.val)
        h = h.next


for tc in tcs:
    ans = Solution().reverseBetween(tc[0], tc[1], tc[2])
    printNode(ans)
    print('==')
