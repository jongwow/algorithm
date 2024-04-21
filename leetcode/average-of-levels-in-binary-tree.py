from typing import Optional, List

# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def averageOfLevels(self, root: Optional[TreeNode]) -> List[float]:
        levels = {}
        queue = []
        queue.append((root, 0))
        while len(queue) > 0:
            [current, current_level] = queue.pop()
            if current.left != None:
                queue.append((current.left, current_level+1))
            if current.right != None:
                queue.append((current.right, current_level+1))
            if not (current_level in levels):
                levels[current_level] = [current.val]
            else:
                levels[current_level].append(current.val)
        ans = [sum(v)/len(v) for v in levels.values()]
        return ans

    def averageOfLevels2(self, root: Optional[TreeNode]) -> List[float]:
        current_queue = [root]
        averages = []
        while len(current_queue):
            next_queue = []
            current_length = len(current_queue)
            current_sum = 0

            while len(current_queue):
                current_node = current_queue.pop()
                current_sum += current_node.val
                if current_node.left != None:
                    next_queue.append(current_node.left)
                if current_node.right != None:
                    next_queue.append(current_node.right)
            averages.append(current_sum / current_length)
            current_queue = next_queue
        return averages


tcs = [
    TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
]

for tc in tcs:
    print(Solution().averageOfLevels(tc))
    print(Solution().averageOfLevels2(tc))
