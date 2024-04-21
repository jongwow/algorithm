from typing import List
import copy


class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        origin = copy.deepcopy(matrix)
        r, c, n = 0, 0, len(matrix)
        while r < n:
            c = 0
            while c < n:
                matrix[r][c] = origin[n - c - 1][r]
                print(origin[n - c - 1][r])
                c += 1
            r += 1
        print(matrix)
        return


tcs = [
    [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
    # [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],
]

for tc in tcs:
    Solution().rotate(tc)
    # print(tc)
