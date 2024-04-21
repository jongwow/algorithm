from typing import List


class Solution:
    def canJump(self, nums: List[int]) -> bool:
        fuel = 0
        for n in nums:
            if fuel < 0:
                return False
            elif n > fuel:
                fuel = n
            fuel -= 1
        return True

    def canJumpV1(self, nums: List[int]) -> bool:
        dp = [-1 for _ in nums]  # -1 이면 처음, 0 이면 visited
        queue = []
        queue.append(0)
        while len(queue):
            cur = queue.pop()
            jumpMax = nums[cur]
            if cur + jumpMax >= len(nums)-1:
                return True
            for jump in range(jumpMax):
                candidate = cur + jump
                if dp[candidate] == -1:
                    dp[candidate] = 0
                    queue.append(candidate+1)
        return False


tcs = [
    [0],
    [1],
    [2, 3, 1, 1, 4],
    [3, 2, 1, 0, 4]
]
for tc in tcs:
    print(Solution().canJump(tc))
