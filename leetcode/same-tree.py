from typing import Optional

# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p == None and q == None:
            return True
        if p == None:
            return False
        if q == None:
            return False
        if p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)


tcs = [
    [TreeNode(1, TreeNode(2, TreeNode(3))),
     TreeNode(1, TreeNode(2, TreeNode(3)))],  # True
    [TreeNode(1, TreeNode(2)), TreeNode(1, None, TreeNode(2))]  # False
]

for tc in tcs:
    print(Solution().isSameTree(tc[0], tc[1]))
