from typing import Optional

# Definition for singly-linked list.


def printNode(h):
    while h != None:
        print(h.val)
        h = h.next


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        if head == None:
            return None

        # gte 가 head 이거나
        # lt 가 head 이거나.
        gte = ListNode(-1)
        gteHead = gte
        lt = ListNode(-1)
        ltHead = lt
        cursor = head
        while cursor != None:
            node = cursor
            if cursor.val >= x:
                gte.next = node
                gte = gte.next
            else:
                lt.next = node
                lt = lt.next
            prev = cursor
            cursor = cursor.next
            prev.next = None
        lt.next = gteHead.next
        return ltHead.next

    def partitionV1(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        if head == None:
            return None

        # gte 가 head 이거나
        # lt 가 head 이거나.
        gte = ListNode(-1)
        gteHead = gte
        lt = ListNode(-1)
        ltHead = lt
        cursor = head
        while cursor != None:
            node = ListNode(cursor.val)
            if cursor.val >= x:
                gte.next = node
                gte = gte.next
            else:
                lt.next = node
                lt = lt.next
            cursor = cursor.next
        lt.next = gteHead.next
        return ltHead.next


tcs = [
    [ListNode(1, ListNode(4, ListNode(3, ListNode(2, ListNode(5, ListNode(2)))))), 3]
]

for tc in tcs:
    ans = Solution().partition(tc[0], tc[1])
    printNode(ans)
