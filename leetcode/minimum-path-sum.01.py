from typing import List


class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        if len(grid) == 1 and len(grid[0]) == 1:
            return grid[0][0]
        # cache[y][x] 는 grid[0][0] 에서부터 grid[y][x] 까지의 최소 길이의 합
        cache = [[0 for _ in grid[0]] for _ in grid]
        # [y][x] 의 최소sum은
        # - [y+1][y], [x][y+1] 중 하나를 선택
        cache[0][0] = grid[0][0]
        for x in range(1, len(grid[0])):
            cache[0][x] = grid[0][x] + cache[0][x-1]
        for y in range(1, len(grid)):
            cache[y][0] = grid[y][0] + cache[y-1][0]
        for y in range(1, len(grid)):
            for x in range(1, len(grid[0])):
                cache[y][x] = grid[y][x] + min(cache[y-1][x], cache[y][x-1])
        answer = min(cache[len(grid)-2][len(grid[0])-1], cache[len(
            grid)-1][len(grid[0])-2]) + grid[len(grid)-1][len(grid[0])-1]
        # print(cache)
        return answer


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
