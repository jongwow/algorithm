from typing import List


class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if len(nums) == 1:
            return False
        m = {}
        for i, n in enumerate(nums):
            if n in m:
                if abs(i-m[n]) <= k:
                    return True
            m[n] = i

        return False


tcs = [
    [[1, 2, 3, 1], 3],
    [[1, 0, 1, 1], 1],
    [[1, 2, 3, 1, 2, 3], 2]
]
for tc in tcs:
    ans = Solution().containsNearbyDuplicate(tc[0], tc[1])
    print(ans)
