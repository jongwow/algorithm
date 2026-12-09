from typing import Optional
# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        if root == None:
            return 0
        n = 0
        q = []
        q.append(root)
        while len(q) != 0:
            c = q.pop()
            n += 1
            if c.left != None:
                q.append(c.left)
            if c.right != None:
                q.append(c.right)
        return n


tc = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)),
              TreeNode(3, TreeNode(6)))
ans = Solution().countNodes(tc)
print(ans)
