# class Solution:
#     def climbStairs(self, n: int) -> int:
#         _cache = {}
#         _cache[1] = 1
#         _cache[2] = 2
#         _cache[3] = 3

#         def solve(nn):
#             if nn in _cache:
#                 return _cache[nn]
#             ret = self.climbStairs(n-2)+self.climbStairs(n-1)
#             _cache[nn] = ret
#             return ret
#         return solve(n)
class Solution:
    def climbStairs(self, n: int) -> int:
        _dp = []
        _dp.append(1)
        _dp.append(2)
        for i in range(1, n-1):
            _dp.append(_dp[i-1] + _dp[i])
        return _dp[n-1]


tcs = [
    1,
    2,
    3,
    4,  # 1111, 22, 112, 121, 211
    # 38
]

for tc in tcs:
    print(Solution().climbStairs(tc))
