from typing import Optional
# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if root == None:
            return False
        current = root
        q = [(current, 0)]
        accSum = 0
        while len(q) != 0:
            (current, accSum) = q.pop()
            accSum += current.val
            if current.left == None and current.right == None:
                if accSum == targetSum:
                    return True
                # else:
                #     accSum -= current.val
            else:
                if current.left != None:
                    q.append((current.left, accSum))
                if current.right != None:
                    q.append((current.right, accSum))
        return False


class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if root == None:
            return False
        if root.left == None and root.right == None:
            return targetSum == root.val
        if root.left != None:
            if self.hasPathSum(root.left, targetSum - root.val) == True:
                return True
        if root.right != None:
            if self.hasPathSum(root.right, targetSum - root.val) == True:
                return True

        return False


a = TreeNode(1, TreeNode(2), TreeNode(3))
a = TreeNode(5,
             TreeNode(4,
                      TreeNode(11,
                               TreeNode(7),
                               TreeNode(2))),
             TreeNode(8,
                      TreeNode(13),
                      TreeNode(4, None, TreeNode(1))))
ans = Solution().hasPathSum(a, 22)

print(ans)
