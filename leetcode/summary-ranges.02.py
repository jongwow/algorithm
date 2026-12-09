from typing import List


class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        if len(nums) == 0:
            return []
        if len(nums) == 1:
            return [f"{nums[0]}"]
        ans = []
        left = 0
        while left < len(nums):
            right = left + 1
            while right < len(nums) and nums[right-1]+1 == nums[right]:
                right += 1
            if left == right - 1:
                ans.append(f"{nums[left]}")
            else:
                ans.append(f"{nums[left]}->{nums[right-1]}")
            left = right
        return ans


tcs = [
    # [0, 1, 2, 4, 5, 7],
    [0, 2, 3, 4, 6, 8, 9]
]
for tc in tcs:
    print(Solution().summaryRanges(tc))
