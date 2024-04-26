
from typing import List, Optional
# Definition for singly-linked list.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        voidNode = ListNode(0)
        voidNode.next = head
        prev = voidNode
        while head and head.next:
            if head.val == head.next.val:  # 동일하다면
                while head and head.next and head.val == head.next.val:  # 같은게 끝날때까지
                    head = head.next
                head = head.next  # 다른게 나오면, 같았던 노드는 버리고
                prev.next = head  # prev 와 head 를 묶어준다.
            else:
                prev = prev.next
                head = head.next
        return voidNode.next

    def deleteDuplicatesV1(self, head: Optional[ListNode]) -> Optional[ListNode]:
        di = {}
        while head != None:
            if head.val in di:
                di[head.val] = False
            else:
                di[head.val] = True
            head = head.next
        voidNode = ListNode(0)
        voidHead = voidNode
        for k in di.keys():
            if di[k]:
                ln = ListNode(k)
                voidHead.next = ln
                voidHead = voidHead.next
        return voidNode.next

    def deleteDuplicatesWrong(self, head: Optional[ListNode]) -> Optional[ListNode]:
        techo = head
        prev = None
        while head != None:
            if prev != None and head.val == prev.val:
                prev.next = head.next
            prev = head
            head = head.next
        return techo


def printList(head: Optional[ListNode]):
    if head == None:
        return

    while head != None:
        print(head.val, end=' ')
        head = head.next
    return


tcs = [
    ListNode(1, ListNode(2, ListNode(3, ListNode(
        3, ListNode(4, ListNode(4, ListNode(5)))))))
]
for tc in tcs:
    ans = Solution().deleteDuplicates(tc)
    printList(ans)
