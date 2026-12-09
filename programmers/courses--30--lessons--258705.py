def solution(n, tops):
    DIV = 10007
    dp = {}

    def sanitize(v):
        if v > DIV:
            return v % DIV
        return v

    def solve(nn):
        if nn in dp:
            return dp[nn]
        if nn == 1:
            if tops[nn-1]:
                return (3, 1)
            else:
                return (2, 1)
        prev = solve(nn-1)
        left = 0
        right = 0
        if tops[nn-1]:
            left = sanitize(sanitize(3*prev[0]) + sanitize(2*prev[1]))
            right = sanitize(1*prev[0] + 1*prev[1])
        else:
            left = sanitize(2*prev[0]) + 1*prev[1]
            right = sanitize(1*prev[0] + 1*prev[1])
        dp[nn] = (left, right)
        return dp[nn]

    ans = solve(n)
    return sum(ans) % DIV


def solution(n, tops):
    DIV = 10007
    dp = {}

    def sanitize(v):
        if v > DIV:
            return v % DIV
        return v
    dp[0] = (3, 1) if tops[0] else (2, 1)

    for i in range(1, n):
        if tops[i]:
            left = sanitize(3*dp[i-1][0] + 2 * dp[i-1][1])
            right = sanitize(1*dp[i-1][0] + 1 * dp[i-1][1])
        else:
            left = sanitize(2 * dp[i-1][0] + 1 * dp[i-1][1])
            right = sanitize(1 * dp[i-1][0] + 1 * dp[i-1][1])
        dp[i] = (left, right)

    return sum(dp[n-1]) % DIV


tcs = [
    # (1, [0]),
    # (4, [1, 1, 0, 1]),
    # (2, [0, 1]),
    (10, [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]),
    # (10000, [0 for _ in range(10000)])

]


for tc in tcs:
    ans = solution(tc[0], tc[1])
    print(ans)
