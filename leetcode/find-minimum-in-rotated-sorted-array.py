from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        # base case
        if nums[0] < nums[-1]:
            return nums[0]
        st = 0
        end = len(nums)-1
        while st < end:
            if nums[st] < nums[end]:
                return nums[st]
            mid = (st+end) // 2
            # print('mid=', nums[mid])
            # if mid == st:
            #     return nums[mid]
            if nums[st] > nums[mid]:
                end = mid
            else:
                st = mid+1
        return nums[st]
        # 중간값
        # 만약 변곡이 왼쪽에 있다면
        # left > mid
        # bs(left+1)
        # mid < right
        # 만약 변곡이 오른쪽에 있따면
        # left < mid
        # mid > right
        return min(nums)


tcs = [
    [3, 4, 5, 1, 2],
    [4, 5, 6, 7, 0, 1, 2],
    [11, 13, 15, 17]
]
for tc in tcs:
    ans = Solution().findMin(tc)
    print(ans)
