class Solution:
    def totalNQueens(self, n: int) -> int:
        # 현재까지 배치된 퀸들의 위치 목록인 queens와 새로운 퀸을 놓으려는 위치 (row, col)
        def is_valid(queens, row, col):
            for r, c in queens:
                if c == col:
                    return False
                if abs(r - row) == abs(c - col):
                    return False
            return True
        # 	재귀적으로 퀸을 배치

        def backTrack(queens, row):
            if row == n:
                return 1
            count = 0
            for col in range(n):
                if is_valid(queens, row, col):
                    queens.append((row, col))
                    count += backTrack(queens, row+1)
                    queens.pop()
            return count
        return backTrack([], 0)
