class Solution:
    def myPow(self, x: float, n: int) -> float:
        if x < 0:
            if n % 2 == 0:
                return self.myPow(-x, n)
            else:
                return -self.myPow(-x, n)
        if n == 0:
            return 1
        if n > 0:
            ret = 1
            prev_ret = 1
            for i in range(n):
                ret *= x
                if prev_ret == ret:
                    return prev_ret
                prev_ret = ret
            return ret
        if n < 0:
            return self.myPow(1/x, -n)


tcs = [
    # [2.0000, 10],
    # [0.00001, 2147483647],
    [-2.00000, 2],
]
for tc in tcs:
    a = Solution().myPow(tc[0], tc[1])
    print(a)
