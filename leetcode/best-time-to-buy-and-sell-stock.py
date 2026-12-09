from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0  # where you buy
        right = 1  # where you sell
        result = 0
        len_prices = len(prices)
        while right < len_prices:
            pr = prices[right]
            pl = prices[left]
            if result < pr - pl:
                result = pr - pl
            if pr < pl:
                left = right
            right += 1
        return result


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        _max = 0
        prev = prices[0]
        for i in range(1, len(prices)):
            _max = max(_max, prices[i] - prev)
            if prev > prices[i]:
                prev = prices[i]
        return _max


tcs = [
    [7, 1, 5, 3, 6, 4],
    [7, 6, 4, 3, 1]
]

for tc in tcs:
    print(Solution().maxProfit(tc))
