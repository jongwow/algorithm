from typing import List

# 3m 37s


class Solution:
    # def twoSum(self, nums: List[int], target: int) -> List[int]:
    #     i = 0
    #     while i < len(nums)-1:
    #         j = i+1
    #         while j < len(nums):
    #             if nums[i] + nums[j] == target:
    #                 return [i, j]
    #             j += 1
    #         i += 1
    #     return [0, 1]

    #: 7 m 28 s ]
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        _map = {}
        i = 0
        while i < len(nums):
            _map[target - nums[i]] = i
            i += 1
        i = 0
        while i < len(nums):
            if nums[i] in _map and _map[nums[i]] != i:
                print(i, nums[i], _map[nums[i]])
                return [_map[nums[i]], i]
            i += 1
        return [0, 1]


tcs = [
    # ([2, 7, 11, 15], 9),
    ([3, 2, 4], 6)
]

for tc in tcs:
    print(Solution().twoSum(tc[0], tc[1]))
