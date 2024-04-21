from typing import Optional

# Definition for a binary tree node.


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxPathSumV2(self, root: Optional[TreeNode]) -> int:
        self.max_sum = float('-inf')

        self.oasis(root)

        return self.max_sum

    def oasis(self, node):
        # don't look back in anger
        if node is None:
            return 0

        l = max(self.oasis(node.left), 0)
        r = max(self.oasis(node.right), 0)

        self.max_sum = max(self.max_sum, node.val + l + r)

        return node.val + max(l, r)

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        cache = {}
        # solve 는 head 를 "포함한" path의 max_sum 을 반환.
        cache[0] = float('-inf')

        def solve(head: Optional[TreeNode]):
            if head == None:  # base case 1
                return 0
            if head in cache:  # cache hit. is it necessary?
                return cache[head]
            candidate = max([head.val, head.val +
                             solve(head.left), head.val+solve(head.right)])
            cache[head] = candidate
            if cache[0] < candidate:
                cache[0] = candidate
            if head.left != None and head.right != None:
                end_path = solve(head.left)+head.val+solve(head.right)
                if cache[0] < end_path:
                    cache[0] = end_path
            return candidate
        solve(root)
        return cache[0]
    # def maxPathSum(self, root: Optional[TreeNode]) -> int:
    #     cache = {}
    #     cache['end'] = -10000

    #     def solve(head: Optional[TreeNode]) -> int:
    #         if head == None:  # base case 1
    #             return 0
    #         if head in cache:  # cache hit
    #             print('hit')
    #             return cache[head]
    #         # base case 2
    #         if head.left == None and head.right == None:
    #             return head.val
    #         # recursive case
    #         # 여기까지, 왼쪽 선택, 오른쪽 선택, 둘 다 선택
    #         # 이것만 선택, 이것과 왼쪽 선택, 왼쪽만 선택, 이것과 오른쪽 선택, 이것과 오른쪽과 왼쪽 선택
    #         candidates = []
    #         right_case, left_case = 0, 0
    #         # 왼쪽 줄기가 만약 head.val + left_case + right_case 일 경우엔 endpoint 임.
    #         # 오른쪽 줄기 또한 마찬가지임.
    #         if head.left != None:
    #             left_case = solve(head.left)
    #             candidates.append(left_case)
    #             candidates.append(left_case + head.val)
    #         if head.right != None:
    #             right_case = solve(head.right)
    #             candidates.append(right_case)
    #             candidates.append(right_case+head.val)
    #         if head.left != None and head.right != None:
    #             end_path = head.val+left_case+right_case
    #             if cache['end'] < end_path:
    #                 cache['end'] = end_path
    #         candidates.append(head.val)
    #         current_val = max(candidates)
    #         # print('current_val:', current_val)
    #         if current_val == 4:
    #             print(candidates)
    #             print(head.val)
    #             print(head.left.val)
    #             print(head.right.val)
    #         # if head.val == -2:
    #         #     print(candidates)
    #         cache[head] = current_val
    #         return current_val
    #     answer = solve(root)
    #     print(answer, cache['end'])
    #     return max(cache['end'], answer)

    # def maxPathSum_Wrong(self, root: Optional[TreeNode]) -> int:
    #     cache = {}

    #     def solve(head: Optional[TreeNode]) -> int:
    #         if head == None:  # base case 1
    #             return 0
    #         if head in cache:  # cache hit
    #             return cache[head]
    #         # base case 2
    #         if head.left == None and head.right == None:
    #             return head.val
    #         # recursive case
    #         # 여기까지, 왼쪽 선택, 오른쪽 선택, 둘 다 선택
    #         # 이것만 선택, 이것과 왼쪽 선택, 왼쪽만 선택, 이것과 오른쪽 선택, 이것과 오른쪽과 왼쪽 선택
    #         candidates = []
    #         right_case, left_case = 0, 0
    #         if head.left != None:
    #             left_case = solve(head.left)
    #             candidates.append(left_case)
    #             candidates.append(left_case + head.val)
    #         if head.right != None:
    #             right_case = solve(head.right)
    #             candidates.append(right_case)
    #             candidates.append(right_case+head.val)
    #         if head.left != None and head.right != None:
    #             candidates.append(head.val+left_case+right_case)
    #         candidates.append(head.val)
    #         current_val = max(candidates)
    #         cache[head] = current_val
    #         return current_val
    #     answer = solve(root)
    #     return answer

# sub problem 으로 치환 가능.
# head, head.left, head.right
# head 에서 가장 최대 합을 찾는 것.
# cache[head] = max(solve(head.left), solve(head.right), solve(head.left) + head.value + solve(head.right))


tcs = [
    TreeNode(1, TreeNode(3), TreeNode(2)),
    # # [-10,9,20,null,null,15,7]
    TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7))),
    TreeNode(2, TreeNode(-1)),  # [2,-1]
    TreeNode(-2, TreeNode(-1)),
    # [1,-2,-3,1,3,-2,null,-1]
    TreeNode(1, TreeNode(-2, TreeNode(1, TreeNode(-1)), TreeNode(3)),
             TreeNode(-3, TreeNode(-2)))

]
for tc in tcs:
    print(Solution().maxPathSumV2(tc))
