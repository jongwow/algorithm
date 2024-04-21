from typing import List


class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        l = len(nums)
        # if l == 1:
        #     return 0
        # if l == 2:
        #     return 0 if nums[0] > nums[1] else 1
        start = 0
        end = l - 1
        while end - start >= 0:
            m = (start + end) // 2
            if m >= l - 1:
                return l-1
            if nums[m-1] < nums[m] and nums[m] > nums[m+1]:
                return m
            elif nums[m-1] > nums[m]:
                end = m - 1
            else:
                start = m + 1
        return 0 if nums[0] > nums[l-1] else l-1

    def findPeakElementV2(self, nums: List[int]) -> int:
        l = len(nums)
        if l == 1:
            return 0
        if l == 2:
            return 0 if nums[0] > nums[1] else 1
        asc = True
        des = True
        for i in range(1, l-1):
            if nums[i-1] < nums[i]:
                asc = True
            else:
                asc = False
            if nums[i+1] < nums[i]:
                des = True
            else:
                des = False
            if asc and des:
                return i
        return 0 if nums[0] > nums[l-1] else l-1

    def findPeakElement_WIP(self, nums: List[int]) -> int:
        l = len(nums)
        if l == 1:
            return 0
        if l == 2:
            return 0 if nums[0] > nums[1] else 1
        if l == 3:
            if nums[0] > nums[1]:
                return 0
            if nums[2] > nums[1]:
                return 2
            return 1
        i = 0
        while i < len(nums)-2:
            return i

    def findPeakElementV1(self, nums: List[int]) -> int:
        m = 0
        for i in range(len(nums)):
            n = nums[i]
            if n > nums[m]:
                m = i
        return m


tcs = [
    # [1, 2, 3, 1],
    # [1, 2, 1, 3, 5, 6, 4],
    # [1],
    # [3, 2, 1],
    # [1, 2, 3],
    [1, 2]
]
for tc in tcs:
    print(Solution().findPeakElement(tc))
