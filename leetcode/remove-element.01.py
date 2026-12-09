from typing import List


class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # s = []
        # for n in nums:
        #     if n != val:
        #         s.append(n)
        # for i in range(len(s)):
        #     nums[i] = s[i]
        # print(s)
        # return len(s)

        left = 0
        right = 0
        while right < len(nums):
            if nums[right] == val:
                right += 1
            else:
                nums[left] = nums[right]
                left += 1
                right += 1
        return left


tcs = [
    # ([3, 2, 2, 3], 3),
    ([0, 1, 2, 2, 3, 0, 4, 2], 2),
]

for tc in tcs:
    print(Solution().removeElement(tc[0], tc[1]))
