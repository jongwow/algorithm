# Definition for a binary tree node.
from typing import Optional, List
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def traverseBT(root: Optional[TreeNode]) -> None:
    queue = [root]
    print('----')

    while len(queue):
        c = queue.pop()
        print(c.val)
        if c.left != None:
            queue.append(c.left)
        if c.right != None:
            queue.append(c.right)
    print('----')


class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root == None:
            return []
        answer = []
        queue_a = deque()
        queue_a.append(root)
        coin = True
        while len(queue_a):
            inner_answer = []
            queue_b = deque()
            while len(queue_a):
                inner_node = queue_a.pop()
                inner_answer.append(inner_node.val)
                if coin:
                    if inner_node.left != None:
                        queue_b.append(inner_node.left)
                    if inner_node.right != None:
                        queue_b.append(inner_node.right)
                else:
                    if inner_node.right != None:
                        queue_b.append(inner_node.right)
                    if inner_node.left != None:
                        queue_b.append(inner_node.left)
            coin = not coin
            answer.append(inner_answer)
            queue_a = queue_b
        return answer


tcs = [
    TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(
        15), TreeNode(7))),  # [[3],[20,9],[15,7]]
    TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(
        3, None, TreeNode(5)))  # [[1], [3, 2], [4, 5]]
]
for tc in tcs:
    ans = Solution().zigzagLevelOrder(tc)
    print(ans)
