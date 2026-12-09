class Solution:
    def mySqrt(self, x: int) -> int:
        if x == 0:
            return 0
        if x == 1:
            return 1
        _m = x // 2
        r = 0
        for i in range(_m+1):
            h = i*i
            if h > x:
                break
            r = i
        return r


tcs = [
    0,
    1,
    2, 4, 8, 9, 15, 16
]
for tc in tcs:
    print(Solution().mySqrt(tc))
