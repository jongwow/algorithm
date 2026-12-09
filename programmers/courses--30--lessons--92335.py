# 2245

def solution(n, k):
    def convert_base(num, base):
        results = []
        while (num // base) != 0:
            mod = num % base
            num = num // base
            results.append(str(mod))
        mod = num % base
        results.append(str(mod))
        results.reverse()
        return ''.join(results)

    def split_zero(arr):
        return filter(lambda x: len(x) != 0, arr.split('0'))

    def is_prime(vv):
        v = int(vv)
        if v == 1:
            return False
        if v == 2:
            return True
        if v == 3:
            return True
        top = min(v, int(v**(1/2)+1))
        for d in range(2, top):
            if v % d == 0:
                return False
        return True

    return sum(1 for x in split_zero(convert_base(n, k)) if is_prime(x))


tcs = [
    (797161, 3),
    (437674, 3)
]

for tc in tcs:
    ans = solution(tc[0], tc[1])
    print(ans)
