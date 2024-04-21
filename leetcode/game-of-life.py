from typing import List


class Solution:
    def gameOfLifeV1(self, board: List[List[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        neighbors = [[-1, -1], [-1, 0], [-1, 1],
                     [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]
        m = len(board)
        n = len(board[0])

        prev = [[0 for _ in range(n)] for _ in range(m)]
        for r in range(m):
            for c in range(n):
                prev[r][c] = board[r][c]

        def isBorder(r, c):
            if r < 0 or c < 0:
                return True
            if r > m-1 or c > n-1:
                return True
            return False

        def isAlive(r, c):
            if isBorder(r, c):
                return False
            return prev[r][c]

        def countNeighborLiveCell(r, c):
            liveCellCount = 0
            for neighbor in neighbors:
                if isAlive(r+neighbor[0], c+neighbor[1]):
                    liveCellCount += 1
            return liveCellCount

        for r in range(m):
            for c in range(n):
                ns = countNeighborLiveCell(r, c)
                if board[r][c] == 0 and ns == 3:
                    board[r][c] = 1
                    continue
                if board[r][c] == 1:
                    if ns < 2:
                        board[r][c] = 0
                    elif ns == 2 or ns == 3:
                        continue
                    elif ns > 3:
                        board[r][c] = 0
                    continue
        print(board)
        return

    def gameOfLife(self, board: List[List[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        neighbors = [[-1, -1], [-1, 0], [-1, 1],
                     [0, -1], [0, 1], [1, -1], [1, 0], [1, 1]]
        m, n = len(board), len(board[0])
        DEAD = 0
        ALIVE = 1
        ALIVE_TO_DEAD = -1
        DEAD_TO_ALIVE = 2

        for r in range(m):
            for c in range(n):
                ns = 0
                for delta_r, delta_c in neighbors:
                    neigh_r, neigh_c = r+delta_r, c+delta_c
                    if 0 <= neigh_r < m and 0 <= neigh_c < n and abs(board[neigh_r][neigh_c]) == ALIVE:
                        ns += 1
                if board[r][c] == 1 and (ns < 2 or ns > 3):
                    board[r][c] = ALIVE_TO_DEAD
                if board[r][c] == 0 and ns == 3:
                    board[r][c] = DEAD_TO_ALIVE

        for r in range(m):
            for c in range(n):
                if board[r][c] == ALIVE_TO_DEAD:
                    board[r][c] = DEAD
                elif board[r][c] == DEAD_TO_ALIVE:
                    board[r][c] = ALIVE
        print(board)
        return


tcs = [
    [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]],
    [[1, 1], [1, 0]]
]
for tc in tcs:
    Solution().gameOfLife(tc)
