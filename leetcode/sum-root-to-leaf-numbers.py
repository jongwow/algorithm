from typing import Optional
# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        # 백트래킹.
        results = []

        def solve(acc: int, n: Optional[TreeNode]) -> None:
            if n == None:
                return
            if n.left == None and n.right == None:  # leaf node
                results.append(acc*10 + n.val)
                return
            if n.right != None:
                solve(acc*10+n.val, n.right)
            if n.left != None:
                solve(acc*10+n.val, n.left)
            return
        solve(0, root)
        # print(results)
        return sum(results)


tcs = [
    # TreeNode(1, TreeNode(2), TreeNode(3)),
    TreeNode(4, TreeNode(9, TreeNode(5), TreeNode(1)), TreeNode(0)),
]

for tc in tcs:
    ans = Solution().sumNumbers(tc)
    print(ans)
