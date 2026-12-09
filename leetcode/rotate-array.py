from typing import List


class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        k = k % (len(nums))
        if k == 0:
            return
        l = len(nums)

        for _ in range(k):
            start_value = nums[0]
            for i in range(len(nums)-1):
                # print((len(nums)-i) % len(nums), len(nums)-1-i)
                nums[(len(nums)-i) % len(nums)] = nums[len(nums)-1-i]
            nums[1] = start_value
            # print(nums)
        # nums[0] = nums[4]
        # nums[4] = nums[3]
        # nums[3] = nums[2]
        # nums[2] = nums[1]
        # nums[1] = nums[0] # start_value
        print(nums)


class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        k = k % (len(nums))
        if k == 0:
            return
        l = len(nums)
        origin_nums = nums[:]
        for i in range(len(nums)):
            nums[i] = origin_nums[(i+l-k) % l]


class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        k = k % (len(nums))

        def reverse(arr, start, end):
            while start < end:
                temp = arr[start]
                nums[start] = nums[end]
                nums[end] = temp
                start += 1
                end -= 1
        reverse(nums, 0, len(nums)-1)
        reverse(nums, 0, k-1)
        reverse(nums, k, len(nums)-1)


tcs = [
    ([1, 2, 3, 4, 5, 6, 7], 3),
    ([-1, -100, 3, 99], 2)
]
for tc in tcs:
    print(Solution().rotate(tc[0], tc[1]))

"""
0,1,2,3,4
4,0,1,2,3
3,4,0,1,2


k = 2 일 때, 0 -> 3이 됨.
(i + l - k)%l
# (0 + 5 - 2) % 5 = 3,
# (1 + 5 - 2) % 5 = 4,
# (2 + 5 - 2) % 5 = 0,
# (3 + 5 - 2) % 5 = 1,
# (4 + 5 - 2) % 5 = 2
"""
