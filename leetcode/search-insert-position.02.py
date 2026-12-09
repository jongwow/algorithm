from typing import List


class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums)
        while low < high:
            mid = (low+high) // 2
            if nums[mid] < target:
                low = mid+1
            elif target < nums[mid]:
                high = mid
            else:
                return mid
        return high


tcs = [
    ([1, 3, 5, 6], 5),
    ([1, 3, 5, 6], 2),
    ([1, 3, 5, 6], 7),
]

for tc in tcs:
    print(Solution().searchInsert(tc[0], tc[1]))
