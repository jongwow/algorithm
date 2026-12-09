from typing import Optional, List
import heapq

# Definition for singly-linked list.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, val):
        # 새로운 값을 힙에 삽입하고, _sift_up 메소드를 호출하여 힙 속성을 유지
        self.heap.append(val)
        self._sift_up(len(self.heap) - 1)

    def remove(self):
        # 힙에서 최솟값을 제거하고, 루트 값을 복원하기 위해 _sift_down 메소드를 호출해 힙 속성 유지
        if len(self.heap) == 0:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()

        min_val = self.heap[0]
        self.heap[0] = self.heap.pop()  # 마지막 요소를 루트로 이동
        self._sift_down(0)
        return min_val

    def peek(self):
        if len(self.heap) == 0:
            return None
        return self.heap[0]

    def size(self):
        return len(self.heap)

    def is_empty(self):
        return len(self.heap) == 0

    def _sift_up(self, idx):
        # 새로운 요소를 삽입한 후, 필요 시 부모와 자리를 바꿔가며 힙 속성을 유지
        parent = (idx - 1) // 2
        while idx > 0 and self.heap[idx] < self.heap[parent]:
            self.heap[idx], self.heap[parent] = self.heap[parent], self.heap[idx]
            idx = parent
            parent = (idx - 1) // 2

    def _sift_down(self, idx):
        # 루트 값을 교체한 후, 필요 시 자식과 자리를 바꿔가며 힙 속성을 유지
        child = 2 * idx + 1
        while child < len(self.heap):
            # 오른쪽 자식이 있고, 오른쪽 자식이 더 작으면 오른쪽 자식을 선택
            if child + 1 < len(self.heap) and self.heap[child + 1] < self.heap[child]:
                child += 1
            # 현재 노드가 자식보다 작다면 종료
            if self.heap[idx] <= self.heap[child]:
                break
            # 자식과 교환
            self.heap[idx], self.heap[child] = self.heap[child], self.heap[idx]
            idx = child
            child = 2 * idx + 1

    def get_heap(self):
        return self.heap[:]


class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if lists == None:
            return None
        if len(lists) == 0:
            return None
        h = MinHeap()

        for n in lists:
            c = n
            while c != None:
                h.insert(c.val)
                c = c.next
        if h.size() == 0:
            return None

        head = h.remove()
        head = ListNode(head)
        node = head
        while h.size() != 0:
            new_node = h.remove()
            new_node = ListNode(new_node)
            node.next = new_node
            node = new_node
        node.next = None

        return head


class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if lists == None:
            return None
        if len(lists) == 0:
            return None
        # 모든 list 를 순회하면서 모든 노드를 heap 에 밀어넣는다.
        # heap 은 min heap 이기 떄문에 그냥 쭉 뽑아내면서 이어붙인다.
        h = []

        for n in lists:
            c = n
            while c != None:
                heapq.heappush(h, c.val)
                c = c.next

        if len(h) == 0:
            return None
        head = heapq.heappop(h)
        head = ListNode(head)
        node = head
        while len(h) != 0:
            new_node = heapq.heappop(h)
            new_node = ListNode(new_node)
            node.next = new_node
            node = new_node
        node.next = None

        return head


def printListNode(a):
    print('new_list:', end=' ')
    while a != None:
        print(a.val, end=' ')
        a = a.next
    print()


class Solution:
    def mergeTwoLists(self, a_list: Optional[ListNode], b_list: Optional[ListNode]) -> Optional[ListNode]:
        if a_list == None:
            return b_list
        if b_list == None:
            return a_list
        a_head = a_list
        b_head = b_list
        if a_head.val < b_head.val:
            a_head.next = self.mergeTwoLists(a_head.next, b_head)
            return a_head
        else:
            b_head.next = self.mergeTwoLists(b_head.next, a_head)
            return b_head

    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if lists == None:
            return None
        if len(lists) == 0:
            return None
        if len(lists) == 1:
            return lists[0]

        while len(lists) > 1:
            a_list = lists.pop()
            b_list = lists.pop()

            new_list = self.mergeTwoLists(a_list, b_list)
            lists.append(new_list)

        return lists[0]


tcs = [
    [ListNode(1, ListNode(4, ListNode(5))), ListNode(
        1, ListNode(3, ListNode(4))), ListNode(2, ListNode(6))],
    # [],
    # [None],
]

for tc in tcs:
    ans = Solution().mergeKLists(tc)
    print(ans)
