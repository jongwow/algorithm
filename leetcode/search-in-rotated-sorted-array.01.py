from typing import List


class Solution:
    #  O(log n)
    def search(self, nums: List[int], target: int) -> int:

        pass

    def searchV1(self, nums: List[int], target: int) -> int:
        # 만약 nums[0]보다 target이 작다면
        # - k보다 큰 인덱스에 존재한다는 의미.
        # - 뒤에서 가는게 빠를수도
        # 만약 nums[0]보다 target이 크다면
        # - k보다 작은 인덱스에 존재한다는 의미.
        # - 앞에서부터 탐색하는게 더 빠를 수도
        if nums[0] == target:
            return 0
        elif nums[0] < target:
            idx = 0
            while idx < len(nums)-1 and nums[idx] < nums[idx+1]:
                if nums[idx] == target:
                    return idx
                idx += 1
            if nums[idx] == target:
                return idx
            return -1
        else:
            idx = len(nums)-1
            while 0 <= idx and nums[idx-1] < nums[idx]:
                if nums[idx] == target:
                    return idx
                idx -= 1
            if nums[idx] == target:
                return idx
            return -1

    def searchBruteForce(self, nums: List[int], target: int) -> int:
        for idx in range(len(nums)):
            if nums[idx] == target:
                return idx
        return -1


tcs = [
    [[4, 5, 6, 7, 0, 1, 2], 0]
]
for tc in tcs:
    # ans = Solution.search(tc)
    ans = Solution().search(nums=tc[0], target=tc[1])
    print(ans)
