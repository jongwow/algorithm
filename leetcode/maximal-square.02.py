from typing import List


class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        def isSquare(start_m, start_n, s):
            for i in range(start_m, start_m+s):
                for j in range(start_n, start_n+s):
                    if matrix[i][j] != '1':
                        return False
            return True
        max_s = 0
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == '1':
                    s = 1
                    if max_s == 0:
                        max_s = 1
                    while i <= len(matrix)-s and j <= len(matrix[0]) - s:
                        if isSquare(i, j, s):
                            max_s = max(max_s, s)
                        s += 1
        # print(isSquare(1, 2, 2))
        return max_s**2


tcs = [
    ([["1", "0", "1", "0", "0"], ["1", "0", "1", "1", "1"],
     ["1", "1", "1", "1", "1"], ["1", "0", "0", "1", "0"]]),
    ([["0", "1"], ["1", "0"]])
]


for tc in tcs:
    print(Solution().maximalSquare(tc))
