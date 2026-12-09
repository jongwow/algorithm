from typing import List


class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        current_max = nums[0]
        maximum = nums[0]
        current_min = nums[0]
        minimum = nums[0]

        for num in nums[1:]:
            current_max = max(num, current_max + num)
            maximum = max(current_max, maximum)
            current_min = min(num, current_min + num)
            minimum = min(current_min, minimum)
        if sum(nums) == minimum:
            return maximum
        return max(maximum, sum(nums) - minimum)
