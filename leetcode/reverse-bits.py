from collections import deque


class Solution:
    def reverseBitsV1(self, n: int) -> int:
        new_n = 0
        bits = deque()
        while n > 0:
            r = n & 1
            bits.append(r)
            n = n >> 1
        while len(bits) < 32:
            bits.append(0)
        # for i in range(32):
        #     print(bits[i], end='')
        # print()
        while len(bits) > 0:
            b = bits.popleft()
            # print(n)
            new_n = new_n | b
            new_n = new_n << 1
        new_n = new_n >> 1
        return new_n

    def reverseBits(self, n: int) -> int:
        t = 2 ** 31
        return n ^ t


tcs = [
    43261596,
    4294967293
]

for tc in tcs:
    print(Solution().reverseBits(tc))
