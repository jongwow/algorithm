from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        _bit = 0
        for n in nums:
            _bit ^= n
        return _bit


tcs = [
    [2, 2, 1],
    [4, 1, 2, 1, 2],
]
for tc in tcs:
    print(Solution().singleNumber(tc))
