# Definition for a binary tree node.
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        if len(nums) == 0:
            return None
        if len(nums) == 1:
            return TreeNode(nums[0])
        if len(nums) == 2:
            return TreeNode(nums[1], TreeNode(nums[0]))
        if len(nums) == 3:
            return TreeNode(nums[1], TreeNode(nums[0]), TreeNode(nums[2]))
        half = len(nums) // 2
        # print('half:', half)
        left = self.sortedArrayToBST(nums[:half])
        # print('left: ', nums[:half])
        right = self.sortedArrayToBST(nums[half+1:])
        # print('right: ', nums[half+1:])
        # print('root:', nums[half])
        root = TreeNode(nums[half], left, right)
        return root


tcs = [
    [-10, -3, 0, 5],
    # [-10, -3, 0, 5, 9]
    # [-10, -3, 0, 5, 9]
]
for tc in tcs:
    ans = Solution().sortedArrayToBST(tc)
    print(ans.val)
    print(ans.left.val)
    # print()
