from typing import List
import math


class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        sum = 0
        hasZeros = False
        for n in nums:
            sum += n
            if n == 0:
                hasZeros = True
        curSum = 0
        maxSum = -math.inf
        minSum = math.inf
        for n in nums:
            curSum += n
            maxSum = max(maxSum, curSum)
            if curSum < 0:
                curSum = 0
        curSum = 0
        for n in nums:
            curSum += n
            minSum = min(minSum, curSum)
            if curSum > 0:
                curSum = 0
        print(maxSum, ":", minSum)
        if sum == minSum and not hasZeros:
            return maxSum
        return max(maxSum, sum-minSum)

    # def maxSubarraySumCircular(self, nums: List[int]) -> int:
    #     if len(nums) == 1:
    #         return nums[0]
    #     res = self.subArrayButCondition(nums+nums[:-1])

    #     return res

    # def subArrayButCondition(self, nums: List[int]) -> int:
    #     print(nums)
    #     dp = [0 for _ in range(len(nums)+1)]
    #     dp2 = [0 for _ in range(len(nums)+1)]
    #     half = (len(nums)+1) // 2
    #     dp[0] = 0
    #     dp2[0] = 0
    #     sum_min = 0
    #     sum_max = nums[0]
    #     for i in range(len(nums)):
    #         current = nums[i] + dp[i]
    #         if i >= half:
    #             # half는 3이고, i 가 3일 때, i-half-1 이 1 이고
    #             # i가 2가됐을 때, a 가 0 이어야함.
    #             # half는 3이기 떄문에 half-1
    #             print('--:', current, dp[i-half+1])
    #             # i-half+1 부터 시작해서
    #             current = current - dp[i - half + 1]
    #         dp[i+1] = current
    #         print('current:', current, i, half)
    #         if sum_max < current - sum_min:
    #             sum_max = current - sum_min
    #         dp2[i+1] = 1
    #         if current < sum_min:
    #             sum_min = current

    #     return sum_max


tcs = [
    [1, -2, 3, -2],
    [5, -3, 5],
    [-3, -2, -3],
]
for tc in tcs:
    ans = Solution().maxSubarraySumCircular(tc)
    print(ans)
