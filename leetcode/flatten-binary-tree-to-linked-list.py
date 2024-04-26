from typing import Optional

# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def printBT(root: Optional[TreeNode]):
    if root == None:
        print('N', end=' ')
        return
    print(root.val, end=' ')
    printBT(root.left)
    printBT(root.right)


class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        if root == None:
            return
        if root.left == None:
            self.flatten(root.right)
            return
        if root.right == None:
            root.right = root.left
            root.left = None
            self.flatten(root.right)
            return
        if root.left != None and root.right != None and root.left.right == None and root.left.left == None and root.right.left == None and root.right.right == None:
            root_right = root.right
            root.right = root.left
            root.left = None
            root.right.left = None
            root.right.right = root_right
            return
        # 왼쪽 트리를 flatten 하기.
        # 오른쪽 트리를 떼서 flatten 하기
        # root.right = flatten
        # root.right의 끝 = flatten_right
        self.flatten(root.left)
        self.flatten(root.right)
        root_right = root.right
        root.right = root.left
        while root.right != None:
            root.left = None
            root = root.right
        root.right = root_right
        return


tcs = [
    # TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)),
    #          TreeNode(5, None, TreeNode(6))),
    TreeNode(1, TreeNode(2), TreeNode(3))
]


for tc in tcs:
    Solution().flatten(tc)
    printBT(tc)
    print()
