from typing import List


class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:
        if not prices:
            return 0
        # dp[k][i] is, maxProfit of k-th transaction, i-th days
        dp = [[0] * len(prices) for _ in range(k+1)]
        for kk in range(1, k+1):
            min_price = prices[0]
            for i in range(1, len(prices)):
                min_price = min(min_price, prices[i] - dp[kk-1][i-1])
                dp[kk][i] = max(dp[kk][i-1], prices[i] - min_price)
        return dp[-1][-1]


tcs = [
    # (2, [2, 4, 1]),
    # (2, [3, 2, 6, 5, 0, 3]),
    (2, [3, 3, 5, 0, 0, 3, 1, 4]
     )
]

for tc in tcs:
    print(Solution().maxProfit(tc[0], tc[1]))
