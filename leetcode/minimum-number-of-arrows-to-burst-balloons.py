from typing import List


class Solution:
    def findMinArrowShots_abort(self, points: List[List[int]]) -> int:
        points = sorted(points)
        current = 0
        while current < len(points):
            current_point = points[current]
            for k in range(current_point[0], current_point[1]+1):
                candidate = current + 1

                while candidate < len(points) and points[candidate][0] <= k and k <= points[candidate][1]:
                    candidate += 1
                gap = current - candidate
        pass

    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points = sorted(points)
        print(points)
        current = 0
        ans = 0
        while current < len(points):
            current_point = points[current]
            candidate = current + 1
            bottom = current_point[1]
            while candidate < len(points) and points[candidate][0] <= bottom:
                if points[candidate][1] < bottom:
                    bottom = points[candidate][1]
                candidate += 1
            ans += 1
            current += (candidate - current)

        return ans


tcs = [
    [[10, 16], [2, 8], [1, 6], [7, 12]],
    [[1, 2], [3, 4], [5, 6], [7, 8]],
    [[1, 2], [2, 3], [3, 4], [4, 5]],
    [[3, 9], [7, 12], [3, 8], [6, 8], [9, 10],
     [2, 9], [0, 9], [3, 9], [0, 6], [2, 8]],
    [[9, 12], [1, 10], [4, 11], [8, 12], [3, 9], [6, 9], [6, 7]]



]
for tc in tcs:
    ans = Solution().findMinArrowShots(tc)
    print(ans)
