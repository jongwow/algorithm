
# 2020 - 2100
def solution(info, n, m):
    dp = {}

    def dfs(sa, sb, po):
        if (sa, sb, po) in dp:
            return dp[(sa, sb, po)]
        if po >= len(info):
            return sa
        result = -1
        ifb = float('inf')
        ifa = float('inf')
        if sb+info[po][1] < m:
            ifb = dfs(sa, sb+info[po][1], po+1)
            result = ifb
        if sa+info[po][0] < n:
            ifa = dfs(sa+info[po][0], sb, po+1)
            result = ifa
        result = min(ifa, ifb)
        dp[(sa, sb, po)] = result
        return result

    answer = dfs(0, 0, 0)
    if answer < n:
        return answer
    return -1


tcs = [
    # ([])
    ([[1, 2], [2, 3], [2, 1]], 4, 4),
    ([[1, 2], [2, 3], [2, 1]], 1, 7),
    ([[3, 3], [3, 3]], 7, 1),
    ([[3, 3], [3, 3]], 6, 1)
]

for tc in tcs:
    ans = solution(tc[0], tc[1], tc[2])
    print(ans)
