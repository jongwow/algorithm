from typing import List
from collections import deque

# [ Time taken: 55 m 31 s ]


class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        # dp[y][x]: (0, 0) 에서 (y, x) 까지의 경로 수
        # dp[y][x] = dp[y+1][x] + dp[y][x+1]
        dp = [[-1 for _ in obstacleGrid[0]] for _ in obstacleGrid]
        y_len = len(obstacleGrid)
        x_len = len(obstacleGrid[0])

        def solve(y, x):
            if y == y_len-1 and x == x_len - 1:
                return 1 if obstacleGrid[y][x] == 0 else 0
            if dp[y][x] != -1:
                return dp[y][x]
            next_down = 0
            if y+1 < y_len and obstacleGrid[y+1][x] != 1:
                next_down = solve(y+1, x)
            next_right = 0
            if x+1 < x_len and obstacleGrid[y][x+1] != 1:
                next_right = solve(y, x+1)
            dp[y][x] = next_down + next_right
            return dp[y][x]
        res = solve(0, 0)
        return res

    def uniquePathsWithObstaclesV2(self, obstacleGrid: List[List[int]]) -> int:
        # dp[y][x]: (0, 0) 에서 (y, x) 까지의 경로 수
        # dp[y][x] = dp[y+1][x] + dp[y][x+1]
        dp = [[-1 for _ in obstacleGrid[0]] for _ in obstacleGrid]
        y_len = len(obstacleGrid)
        x_len = len(obstacleGrid[0])

        def solve(y, x):
            if y >= y_len or x >= x_len:
                return 0
            if obstacleGrid[y][x] == 1:
                return 0
            if y == y_len-1 and x == x_len - 1:
                return 1
            if dp[y][x] != -1:
                return dp[y][x]
            dp[y][x] = solve(y+1, x) + solve(y, x+1)
            return dp[y][x]
        res = solve(0, 0)
        return res

    def uniquePathsWithObstaclesV1(self, obstacleGrid: List[List[int]]) -> int:
        # BFS
        # 정답이면 count +=1
        count = 0
        queue = deque()
        if obstacleGrid[0][0] != 1:
            queue.append((0, 0))
        while len(queue) > 0:
            current = queue.popleft()
            if current[0] == len(obstacleGrid)-1 and current[1] == len(obstacleGrid[0]) - 1:
                count += 1
                continue
            next_down = (current[0]+1, current[1])
            next_right = (current[0], current[1]+1)
            if next_down[0] < len(obstacleGrid) and obstacleGrid[next_down[0]][next_down[1]] != 1:
                queue.append(next_down)
            if next_right[1] < len(obstacleGrid[0]) and obstacleGrid[next_right[0]][next_right[1]] != 1:
                queue.append(next_right)
        return count


tcs = [
    [[1, 0]],
    # [[0,0,0,0,0,1,0,1,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,1,0,0,0,0,1,0,1,0,1,0,0],[1,0,0,0,0,0,1,0,0,0,0,0,1,0,1,1,0,1],[0,0,0,1,0,0,1,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0],[0,0,0,0,0,1,0,0,0,0,1,1,0,1,0,0,0,0],[1,0,0,0,1,0,0,1,0,0,0,0,0,0,0,0,1,0],[0,0,0,0,1,0,0,0,1,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[1,1,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0],[0,0,1,0,1,0,0,0,0,0,0,1,0,0,0,0,0,0],[0,1,0,0,0,1,0,0,0,0,0,0,0,0,1,0,0,0],[0,0,1,0,0,0,0,1,0,0,0,0,0,1,0,0,0,1],[0,1,0,1,0,1,0,0,0,0,0,0,0,1,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1],[1,0,1,1,0,0,0,0,0,0,1,0,1,0,0,0,1,0],[0,0,0,1,0,0,0,0,1,1,1,0,0,1,0,1,1,0],[0,1,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],[0,1,1,0,0,1,0,0,0,0,0,0,0,1,1,0,0,0],[0,0,0,0,0,0,1,0,1,0,0,1,0,1,1,1,0,0],[0,0,0,1,0,0,0,0,0,0,0,0,0,0,1,0,1,1],[0,1,0,0,0,0,0,0,0,0,1,0,1,0,1,0,1,0],[1,0,0,1,0,1,0,0,1,0,0,0,0,0,0,0,0,0],[0,0,0,1,0,0,1,0,0,0,0,0,0,0,0,0,0,0],[0,1,0,0,0,0,0,1,0,0,0,0,0,0,1,1,1,0],[1,0,1,0,1,0,0,0,0,0,0,1,1,0,0,0,0,1],[1,0,0,0,0,0,1,1,0,0,0,1,0,0,0,0,0,0]],
    # [[0, 0, 0], [0, 1, 0], [0, 0, 0]],
    # [[0, 1], [0, 0]],
    # [[1]]
]

for tc in tcs:
    print(Solution().uniquePathsWithObstaclesV2(tc))
