from typing import List


class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        zr = False
        zc = False
        r, c = 0, 0
        while r < len(matrix):
            if matrix[r][0] == 0:
                zc = 0
            r += 1

        r, c = 0, 0
        while c < len(matrix[0]):
            if matrix[0][c] == 0:
                zr = 0
            c += 1
        r, c = 1, 1
        while r < len(matrix):
            c = 0
            while c < len(matrix[r]):
                if matrix[r][c] == 0:
                    matrix[0][c] = 0
                    matrix[r][0] = 0
                c += 1
            r += 1
        r, c = 0, 0

        while r < len(matrix):
            if matrix[r][0] == 0:
                c = 1
                while c < len(matrix[r]):
                    matrix[r][c] = 0
                    c += 1
            r += 1
        r, c = 0, 0
        while c < len(matrix[0]):
            if matrix[0][c] == 0:
                r = 1
                while r < len(matrix):
                    matrix[r][c] = 0
                    r += 1
            c += 1
        return

    def setZeroesV2(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        r, c = 0, 0
        zrs = []
        zcs = []
        while r < len(matrix):
            c = 0
            while c < len(matrix[r]):
                if matrix[r][c] == 0:
                    zrs.append(r)
                    zcs.append(c)
                c += 1
            r += 1

        for zr in zrs:
            i = 0
            while i < len(matrix[zr]):
                matrix[zr][i] = 0
                i += 1
        for zc in zcs:
            i = 0
            while i < len(matrix):
                matrix[i][zc] = 0
                i += 1
        print(matrix)
        return

    def setZeroesv1(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        r, c = 0, 0
        zrs = []
        zcs = []
        while r < len(matrix):
            c = 0
            while c < len(matrix[r]):
                if matrix[r][c] == 0:
                    zrs.append(r)
                    zcs.append(c)
                c += 1
            r += 1

        for zr in zrs:
            i = 0
            while i < len(matrix[zr]):
                matrix[zr][i] = 0
                i += 1
        for zc in zcs:
            i = 0
            while i < len(matrix):
                matrix[i][zc] = 0
                i += 1
        print(matrix)
        return


tcs = [
    [[1, 1, 1], [1, 0, 1], [1, 1, 1]],
    [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
]
for tc in tcs:
    print(Solution().setZeroes(tc))

    # if rr != -1:
    #     repeat_c = 0
    #     while repeat_c < len(matrix[rr]):
    #         matrix[rr][repeat_c] = 0
    #         repeat_c += 1
    # if cc != -1:
    #     repeat_r = 0
    #     while repeat_r < len(matrix):
    #         matrix[repeat_r][cc] = 0
    #         repeat_r += 1
