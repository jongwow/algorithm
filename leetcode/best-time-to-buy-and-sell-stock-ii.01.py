from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        idx = 1
        previous = prices[0]
        gap = 0
        answer = 0
        while idx < len(prices):
            current_price = prices[idx]
            if previous < current_price:
                gap = current_price - previous
                answer += gap
            # else:
                # gap = 0
            previous = current_price
            idx += 1
        # print(in_sum)
        return answer


"""
K 개의 거래에서 i 번째 날ㅔ 우는 이ㄴ dp
"""

tcs = [
    [7, 1, 5, 3, 6, 4],
    [1, 2, 3, 4, 5],
    [7, 6, 4, 3, 1]
]
for tc in tcs:

    print(Solution().maxProfit(tc))
