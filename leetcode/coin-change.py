from typing import List


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [float('inf')] * (amount+1)
        dp[0] = 0
        for coin in coins:
            for v in range(coin, amount+1):
                dp[v] = min(dp[v], dp[v-coin] + 1)
        return dp[amount] if dp[amount] != float('inf') else -1

    def coinChangeV2(self, coins: List[int], amount: int) -> int:
        coins.sort(reverse=True)

        dp = {}

        def solve(v):
            if v in dp and dp[v] != None:  # 이미 계산했던 값이라면 그대로 반환
                return dp[v]
            if v == 0:  # Base Case
                return 0
            if v < 0:
                return -1

            ret = float('inf')
            for coin in coins:  # 코인 순회
                if v-coin >= 0:
                    s = solve(v-coin)
                    if s >= 0:
                        ret = min(ret, s+1)
            dp[v] = ret if ret != float('inf') else -1
            return dp[v]
        ret = solve(amount)
        return ret

    def coinChangeV1(self, coins: List[int], amount: int) -> int:
        # --  만약 amount <, return false
        # if amount == 0, return count
        # i = 1 to n
        # if coins[i] < amount - acc
        # - if self.coinChange(coins, amount-coins[i]) != -1
        # return it.
        # return false
        # else:
        # break?
        coins.sort(reverse=True)
        print(coins)
        q = []
        q.append((amount, 0))
        while len(q) != 0:
            left, count = q.pop(0)
            if left == 0:
                return count
            for coin in coins:
                if coin <= left:
                    q.append((left-coin, count+1))
        return -1


tcs = [
    [[186, 419, 83, 408], 6249],
    [[1, 2, 5], 11],
    [[2, 5, 10, 1], 27],
    [[1, 2147483647], 2],
    [[2], 3],
    [[1], 0],
    [[1, 2, 5], 100],
]
# 3
# 4
# 2
# -1
# 0
# 20
for tc in tcs:
    ans = Solution().coinChange(tc[0], tc[1])
    print(ans)
