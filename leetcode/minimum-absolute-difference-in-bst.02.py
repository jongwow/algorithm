# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
        arr = []

        def traversal(n: Optional[TreeNode]):
            if n == None:
                return
            traversal(n.left)
            arr.append(n.val)
            traversal(n.right)

        traversal(root)

        _min = abs(arr[0] - arr[1])
        for i in range(len(arr)-1):
            _min = min(_min, abs(arr[i] - arr[i+1]))
        return _min


tcs = [
    TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(6))
]

for tc in tcs:
    print(Solution().getMinimumDifference(tc))
