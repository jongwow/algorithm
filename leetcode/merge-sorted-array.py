from typing import List


class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:

        idx = len(nums1)
        left = len(nums1) - n
        right = len(nums2)
        while idx > 0 and left > 0 and right > 0:
            next_val = nums1[idx-1]
            if nums1[left-1] < nums2[right-1]:
                next_val = nums2[right-1]
                right -= 1
            else:
                next_val = nums1[left-1]
                left -= 1
            nums1[idx-1] = next_val
            idx -= 1
        while right > 0:
            nums1[idx - 1] = nums2[right-1]
            right -= 1
            idx -= 1
        return nums1


tcs = [
    [[1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3],
    [[1], 1, [], 0],
    [[0], 0, [1], 1],
]

for tc in tcs:
    ans = Solution().merge(tc[0], tc[1], tc[2], tc[3])
    print(ans)
