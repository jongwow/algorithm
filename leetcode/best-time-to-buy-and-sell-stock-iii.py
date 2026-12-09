from typing import List
from collections import defaultdict

# dp를 2차원 딕셔너리 대신 defaultdict로 최적화
dp = defaultdict(dict)


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}

        def maxProfitBase(start: int, end: int) -> int:
            if start in dp:
                if end in dp[start]:
                    return dp[start][end]
            else:
                dp[start] = {}
            left = start  # where you buy
            the_start = start
            right = start+1
            the_end = right
            result = 0
            while right < end:
                pr = prices[right]
                pl = prices[left]
                if result < pr - pl:
                    the_start = left
                    the_end = right
                    result = pr - pl
                if pr < pl:
                    left = right
                right += 1
            # [start ~ the_start][the_end ~ end] = result
            for st in range(start, the_start):
                for en in range(the_end, end):
                    if st in dp:
                        dp[st][en] = result
                    else:
                        dp[st] = {}
                        dp[st][en] = result
            return result

        rest = 0
        for i in range(0, len(prices)):
            left = maxProfitBase(0, i)
            right = maxProfitBase(i, len(prices))
            rest = max(rest,  left+right)
            # print('i:', i, 'left:', left, 'right:', right, '=', rest)
        # print('===', maxProfitBase(0, len(prices)))
        return rest


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy1, buy2 = float('inf'), float('inf')
        sell1, sell2 = 0, 0

        for price in prices:
            buy1 = min(buy1, price)
            sell1 = max(sell1, price-buy1)
            buy2 = min(buy2, price - sell1)
            sell2 = max(sell2, price - buy2)

        return sell2


tcs = [
    [3, 3, 5, 0, 0, 3, 1, 4],
    [1, 2, 3, 4, 5],
    [7, 6, 4, 3, 1],
]
for tc in tcs:
    print(Solution().maxProfit(tc))

    # def maxProfitBase(count: int, start: int) -> int:
    #     if count == 0:
    #         return 0
    #     left = start  # where you buy
    #     next_start = start
    #     right = 1  # where you sell
    #     result = 0
    #     len_prices = len(prices) - start
    #     while right < len_prices:
    #         pr = prices[right]
    #         pl = prices[left]
    #         if result < pr - pl:
    #             result = pr - pl
    #             next_start = right
    #         if pr < pl:
    #             left = right
    #         right += 1
    #     print('result: ', result)
    #     if next_start == len(prices) - 1:
    #         return result
    #     return result + maxProfitBase(1, next_start)
