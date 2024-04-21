class Solution1:
    def addBinary(self, a: str, b: str) -> str:
        def getBit(a: str) -> int:
            return ord(a) - ord('0')
        l_a = len(a)
        l_b = len(b)
        n = 0
        ans = []
        while not (l_a == 0 and l_b == 0):
            aa = getBit(a[l_a-1]) if l_a > 0 else 0
            bb = getBit(b[l_b-1]) if l_b > 0 else 0
            bit = aa + bb + n
            if bit == 0:
                n = 0
                c = 0
            elif bit == 1:
                n = 0
                c = 1
            elif bit == 2:
                n = 1
                c = 0
            else:
                n = 1
                c = 1
            if l_a > 0:
                l_a -= 1
            if l_b > 0:
                l_b -= 1
            ans.append(c)
        if n != 0:
            ans.append(n)
        ans.reverse()
        answer = ''.join(map(str, ans))
        return answer


class Solution2:
    def addBinary(self, a: str, b: str) -> str:
        a_int = 0
        b_int = 0
        for bit in a:
            a_int = (a_int << 1) | int(bit)
        for bit in b:
            b_int = (b_int << 1) | int(bit)
        c_int = a_int + b_int
        answer = ""
        while c_int:
            remainder = c_int % 2
            answer = str(remainder)+answer
            c_int = c_int // 2
        return answer


class Solution:
    def addBinary(self, a: str, b: str) -> str:
        a_idx, b_idx, r = len(a), len(b), 0
        answer = []
        while a_idx > 0 or b_idx > 0:
            a_int = 0 if a_idx == 0 else int(a[a_idx-1])
            if a_idx != 0:
                a_idx -= 1
            b_int = 0 if b_idx == 0 else int(b[b_idx-1])
            if b_idx != 0:
                b_idx -= 1
            c = a_int ^ b_int ^ r
            r = (a_int & b_int) | (b_int & r) | (a_int & r)
            if c:
                answer.append('1')
            else:
                answer.append('0')
        if r == 1:
            answer.append('1')
        answer.reverse()
        return ''.join(map(str, answer))


tcs = [
    # ["11", "1"],
    # ["1010", "1011"]
    # ["0", "0"]
    ["1", "111"]
]
for tc in tcs:
    print(Solution().addBinary(tc[0], tc[1]))
