from typing import List


class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        yy = len(grid)
        xx = len(grid[0])
        cache = [[0 for _ in grid[0]] for _ in grid]

        def solve(y, x):
            if y == yy-1 and x == xx-1:
                return grid[y][x]
            if cache[y][x] != 0:
                return cache[y][x]
            if y == yy-1:
                cache[y][x] = solve(y, x+1) + grid[y][x]
            elif x == xx-1:
                cache[y][x] = solve(y+1, x) + grid[y][x]
            else:
                cache[y][x] = min(solve(y+1, x), solve(y, x+1))+grid[y][x]
            return cache[y][x]
        return solve(0, 0)


tcs = [
    [[1, 3, 1], [1, 5, 1], [4, 2, 1]],  # 7
    [[1, 2, 3], [4, 5, 6]],  # 12
    [[1]],
    [[1], [1]],
    [[1, 2, 3]],
    [[1], [2]],
]

for tc in tcs:
    ans = Solution().minPathSum(tc)
    print(ans)
