from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        _max = 0
        prev = prices[0]
        for i in range(1, len(prices)):
            _max = max(_max, prices[i]-prev)
            if prev > prices[i]:
                prev = prices[i]
        return _max


tcs = [
    [7, 6, 4, 3, 1]
]
for tc in tcs:
    print(Solution().maxProfit(tc))
