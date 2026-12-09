# Definition for a binary tree node.
from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root == None:
            return 0
        return max(self.maxDepth(root.left), self.maxDepth(root.right)) + 1


tcs = [
    TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
]

for tc in tcs:
    print(Solution().maxDepth(tc))
