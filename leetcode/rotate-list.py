from typing import Optional
# Definition for singly-linked list.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def printNode(head: Optional[ListNode]):
    while head != None:
        print(head.val, end=' ')
        head = head.next
    print()


class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        if head == None:  # base case
            return head
        # 한바퀴도는건 제거.
        l = 0
        cursor = head
        tail = None
        while cursor != None:
            tail = cursor
            cursor = cursor.next
            l += 1
        k = k % l
        # 뒤에서 k 번째가 가장 처음이 되어야 한다.
        # 뒤에서 k 번째 = l - k
        if k == 0:  # base case, 제자리.
            return head
        cursor = head
        cnt = 0
        while cnt < l - k - 1:
            cnt += 1
            cursor = cursor.next
        new_head = cursor.next
        cursor.next = None  # 이제 tail
        tail.next = head
        return new_head


tcs = [
    # [ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5))))), 2],
    [ListNode(0, ListNode(1, ListNode(2))), 4]
]

for tc in tcs:
    printNode(tc[0])
    res = Solution().rotateRight(tc[0], tc[1])
    printNode(res)
