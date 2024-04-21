from typing import List
from queue import PriorityQueue


class Solution:
    def jump(self, nums: List[int]) -> int:
        print(nums)
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return 0
        for (idx, val) in enumerate(nums):
            if idx + val >= len(nums) - 1:
                return self.jump(nums[:idx+1]) + 1
        return 0

    def jumpV1(self, nums: List[int]) -> int:
        M = 10000
        queue = PriorityQueue()
        if len(nums) == 0:
            return 0

        visited = [False for _ in nums]
        visited[0] = True
        queue.put(nums[0])
        currentIdx = 0
        while len(queue) > 0:
            c = queue.get()
            i = M - c
            nums[i]

        # queue.put(M-n)

        # make it greedy?
        # 뒤에서부터?
        #
        # possible
        # BFS
        # visited

        pass


tcs = [
    # [1],
    # [0],
    # [2, 3, 1, 1, 4],
    # [2, 3, 0, 1, 4],
    # [1, 1],
    # [2, 1, 2],
    # [1, 1, 2],
    # [6, 1, 2]
]

for tc in tcs:
    print(Solution().jump(tc))
