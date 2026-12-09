from typing import List


class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        half = len(nums) // 2
        bucket = {}
        for n in nums:
            if n in bucket:
                bucket[n] += 1
            else:
                bucket[n] = 1
            if bucket[n] > half:
                return n
        return nums[half]


class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums.sort()
        return nums[len(nums)//2]


class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        candidate = nums[0]
        cnt = 0
        for n in nums:
            if cnt == 0:
                candidate = n
            if n == candidate:
                cnt += 1
            else:
                cnt -= 1
        return candidate


tcs = [
    [3, 2, 3],
    [2, 2, 1, 1, 1, 2, 2],
]

for tc in tcs:
    print(Solution().majorityElement(tc))
