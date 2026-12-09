from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 1

        valid_index = 0
        iter_index = 1
        while iter_index < len(nums):
            if nums[iter_index] == nums[valid_index]:
                iter_index += 1
            else:
                valid_index += 1
                nums[valid_index] = nums[iter_index]
                iter_index += 1
        return valid_index + 1


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 1

        valid_index = 0
        iter_index = 1
        while iter_index < len(nums):
            if nums[iter_index] != nums[valid_index]:
                valid_index += 1
                nums[valid_index] = nums[iter_index]
            iter_index += 1
        return valid_index + 1


tcs = [
    [1, 1, 2],
    [0, 0, 1, 1, 1, 2, 2, 3, 3, 4],
]

for tc in tcs:
    print(Solution().removeDuplicates(tc))
