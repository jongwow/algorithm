from typing import List

# Definition for a QuadTree node.


class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight


class Solution:
    # 모든 value가 동일한지 확인
    # - 만약 동일하면 -> node 생성해서 반환
    # n을 반씩 나눠서
    # - topLeft = self.construct 호출
    # - ...
    # 합쳐서 반환

    def same(self, grid: List[List[int]], a, b, c, d) -> bool:
        st = grid[a][b]
        for i in range(a, c):
            for j in range(b, d):
                if st != grid[i][j]:
                    return False
        return True

    def inner_construct(self, grid: List[List[int]], a, b, c, d) -> 'Node':
        if self.same(grid, a, b, c, d):
            return Node(True if grid[a][b] else False, True, None, None, None, None)
        new_r = (a + c) // 2
        new_c = (b + d) // 2
        gridTopLeft = self.inner_construct(grid, a, b, new_r, new_c)
        gridTopRight = self.inner_construct(grid, a, new_c, new_r, d)
        gridBottomLeft = self.inner_construct(grid, new_r, b, c, new_c)
        gridBottomRight = self.inner_construct(grid, new_r, new_c, c, d)
        node = Node(False, False, gridTopLeft, gridTopRight,
                    gridBottomLeft, gridBottomRight)
        return node

    def construct(self, grid: List[List[int]]) -> 'Node':
        n = len(grid)
        return self.inner_construct(grid, 0, 0, n, n)


class Solution_v2:
    # 모든 value가 동일한지 확인
    # - 만약 동일하면 -> node 생성해서 반환
    # n을 반씩 나눠서
    # - topLeft = self.construct 호출
    # - ...
    # 합쳐서 반환

    def same(self, grid: List[List[int]], a, b, c, d) -> bool:
        st = grid[a][b]
        for i in range(a, c):
            for j in range(b, d):
                if st != grid[i][j]:
                    return False
        return True

    def inner_construct(self, grid: List[List[int]], a, b, c, d) -> 'Node':
        if self.same(grid, a, b, c, d):
            return Node(True if grid[a][b] else False, True, None, None, None, None)
        new_r = (a + c) // 2
        new_c = (b + d) // 2
        gridTopLeft = self.inner_construct(grid, a, b, new_r, new_c)
        gridTopRight = self.inner_construct(grid, a, new_c, new_r, d)
        gridBottomLeft = self.inner_construct(grid, new_r, b, c, new_c)
        gridBottomRight = self.inner_construct(grid, new_r, new_c, c, d)
        node = Node(False, False, gridTopLeft, gridTopRight,
                    gridBottomLeft, gridBottomRight)
        return node

    def construct(self, grid: List[List[int]]) -> 'Node':
        if len(grid) == 2:
            tl = Node(True if grid[0][0] else False,
                      True, None, None, None, None)
            tr = Node(True if grid[0][1] else False,
                      True, None, None, None, None)
            bl = Node(True if grid[1][0] else False,
                      True, None, None, None, None)
            br = Node(True if grid[1][1] else False,
                      True, None, None, None, None)
            return Node(True, False,  tl, tr, bl, br)
        n = len(grid)
        return self.inner_construct(grid, 0, 0, n, n)


class Solution_v1:
    # 모든 value가 동일한지 확인
    # - 만약 동일하면 -> node 생성해서 반환
    # n을 반씩 나눠서
    # - topLeft = self.construct 호출
    # - ...
    # 합쳐서 반환

    def same(self, grid: List[List[int]]) -> bool:
        print(grid)
        init = grid[0][0]
        for r in grid:
            for c in r:
                if c != init:
                    return False
        return True

    def construct(self, grid: List[List[int]]) -> 'Node':
        if len(grid) == 2:
            return Node(True, False, True if grid[0][0] else False, True if grid[0][1] else False, True if grid[1][0] else False, True if grid[1][1] else False)
        if self.same(grid):
            return Node(True if grid[0][0] else False, True)
        n = len(grid)
        half = n // 2
        print('half: ', half)
        gridTopLeft = self.construct(grid[:half][:half])
        gridTopRight = self.construct(grid[:half][half:])
        gridBottomLeft = self.construct(grid[half:][:half])
        gridBottomRight = self.construct(grid[half:][half:])
        node = Node(False, False, gridTopLeft, gridTopRight,
                    gridBottomLeft, gridBottomRight)
        return node


# ans = Solution().construct()
tcs = [
    [[0, 1], [1, 0]],
    [[1, 1, 1, 1, 0, 0, 0, 0], [1, 1, 1, 1, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1], [
        1, 1, 1, 1, 0, 0, 0, 0], [1, 1, 1, 1, 0, 0, 0, 0], [1, 1, 1, 1, 0, 0, 0, 0], [1, 1, 1, 1, 0, 0, 0, 0]],
    [[0, 0], [0, 0]],
    [[1, 1], [1, 1]]

]
for tc in tcs:
    ans = Solution().construct(tc)
