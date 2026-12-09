# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x, left=None, right=None):
        self.val = x
        self.left = left
        self.right = right


class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        """
        dfs 로 탐색하다가
        찾으면 path 를 mark
        중복 mark 된 것 중 가장 depth 가 긴 것
        """
        def dfs(n: 'TreeNode', target: 'TreeNode', path: list):
            if n.val == target.val:
                return path
            if n.left != None:
                path.append(n.left.val)
                ans = dfs(n.left, target, path)
                if ans != None:
                    return ans
                path.pop()
            if n.right != None:
                path.append(n.right.val)
                ans = dfs(n.right, target, path)
                if ans != None:
                    return ans
                path.pop()
            return None
        p_ancestor = dfs(root, p, [root.val])
        q_ancestor = dfs(root, q, [root.val])
        idx = 0
        while idx < len(p_ancestor) and idx < len(q_ancestor):
            if p_ancestor[idx] == q_ancestor[idx]:
                idx += 1
                continue
            break
        return TreeNode(p_ancestor[idx-1])


tcs = [
    [
        TreeNode(3,
                 TreeNode(5,
                          TreeNode(6),
                          TreeNode(2,
                                   TreeNode(7),
                                   TreeNode(4)
                                   )
                          ),
                 TreeNode(1,
                          TreeNode(0),
                          TreeNode(8)
                          )
                 ),
        TreeNode(5),
        TreeNode(1)
    ],
    [
        TreeNode(3,
                 TreeNode(5,
                          TreeNode(6),
                          TreeNode(2,
                                   TreeNode(7),
                                   TreeNode(4)
                                   )
                          ),
                 TreeNode(1,
                          TreeNode(0),
                          TreeNode(8)
                          )
                 ),
        TreeNode(5),
        TreeNode(4)
    ],
    [
        TreeNode(1,
                 TreeNode(2)),
        TreeNode(1),
        TreeNode(2)
    ]
]

for tc in tcs:
    ans = Solution().lowestCommonAncestor(tc[0], tc[1], tc[2])
    print(ans.val)
