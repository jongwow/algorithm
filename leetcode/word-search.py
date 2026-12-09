from typing import List


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # visited
        visited = [[False for _ in range(len(board[0]))]
                   for _ in range(len(board))]
        candidates = []
        c = word[0]
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == c:
                    candidates.append((i, j))
        flag = False

        def travel(r, c, w):
            res = False
            if len(w) == 0:
                return True
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr = r+dr
                nc = c+dc
                if nr >= 0 and nr < len(board) and nc >= 0 and nc < len(board[0]) and visited[nr][nc] != True and board[nr][nc] == w[0]:
                    visited[nr][nc] = True
                    res = res or travel(nr, nc, w[1:])
                    visited[nr][nc] = False
            return res
        for candidate in candidates:
            i, j = candidate
            visited[i][j] = True
            res = travel(i, j, word[1:])
            if res:
                return True
            visited[i][j] = False
        return False


tcs = [
    [[["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCCED"],
    [[["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCB"]
]


for tc in tcs:
    ans = Solution().exist(tc[0], tc[1])
    print(ans)
