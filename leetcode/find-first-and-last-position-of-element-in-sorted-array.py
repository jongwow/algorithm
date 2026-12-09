from typing import List


class Solution:
    def searchRangeV1(self, nums: List[int], target: int) -> List[int]:
        start = -1
        end = -1
        for i in range(len(nums)):
            if nums[i] == target and start == -1:
                start = i
            if nums[i] == target:
                end = i
        return [start, end]

    def searchRange(self, nums: List[int], target: int) -> List[int]:
        def bs(nums, target):
            start = 0
            end = len(nums) - 1
            while end - start >= 0:
                mid = (start + end) // 2
                if nums[mid] == target:
                    return mid
                elif nums[mid] > target:
                    end = mid - 1
                else:
                    start = mid + 1
            return -1
        v = bs(nums, target)
        if v == -1:
            return [-1, -1]
        start = v
        end = v
        while start > 0 and nums[start-1] == target:
            start -= 1
        if nums[0] == target:
            start = 0
        while end < len(nums)-1 and nums[end+1] == target:
            end += 1
        if nums[-1] == target:
            end = len(nums)-1
        return [start, end]


tcs = [
    [[5, 7, 7, 8, 8, 10], 8],
    [[5, 7, 7, 8, 8, 10], 6],
    [[], 0],
    [[1], 1]
]

for tc in tcs:
    ans = Solution().searchRange(tc[0], tc[1])
    print(ans)
