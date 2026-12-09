from typing import Optional

# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        if root == None:
            return True
        arr1 = []
        arr2 = []

        def inOrder1(n: Optional[TreeNode]):
            if n == None:
                arr1.append(None)
                return
            arr1.append(n.val)
            inOrder1(n.left)
            inOrder1(n.right)

        def inOrder2(n: Optional[TreeNode]):
            if n == None:
                arr2.append(None)
                return
            arr2.append(n.val)
            inOrder2(n.right)
            inOrder2(n.left)

        inOrder1(root)
        inOrder2(root)

        if len(arr1) != len(arr2):
            return False
        for i in range(len(arr1)):
            if arr1[i] != arr2[i]:
                return False
        return True


tcs = [
    TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)),
             TreeNode(2, TreeNode(4), TreeNode(3))),
    TreeNode(1, TreeNode(2, TreeNode(2)), TreeNode(2, TreeNode(2))),
]

for tc in tcs:
    print(Solution().isSymmetric(tc))
