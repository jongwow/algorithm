# 2027 - 2108
def decoder(x):
    # 1부터 시작
    base = 0
    for c in x:
        base = base * 26 + (ord(c) - ord('a')+1)
    return base


def encoder(n):
    ret = []
    while n != 0:
        n -= 1
        r = n % 26
        n //= 26
        ret.append(chr(ord('a')+r))
    return ''.join(ret[::-1])


def solution(n, bans):
    bans.sort(key=lambda x: (len(x), x))
    # print(bans)
    d = 0
    for ban in bans:
        a = decoder(ban)
        # print('v', a)
        if a <= n:
            d += 1
            n += 1
    # print('n =', n)
    # print('d =', d)
    ret = encoder(n)
    return ret


tcs = [
    (30, ["d", "e", "bb", "aa", "ae"]),
    (7388, ["gqk", "kdn", "jxj", "jxi", "fug", "jxg", "ewq", "len", "bhc"])
]

for tc in tcs:
    ans = solution(tc[0], tc[1])
    print(ans)
