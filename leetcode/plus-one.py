from typing import List


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        v = 0
        for digit in digits:
            v *= 10
            v += digit
        v += 1
        result = []
        while v != 0:
            n = v % 10
            result.append(n)
            v = v // 10
        result.reverse()
        return result


tcs = [
    [1, 2, 3]
]


for tc in tcs:
    print(Solution().plusOne(tc))
