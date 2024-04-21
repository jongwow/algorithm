from typing import List
from fractions import Fraction


def toto(a):
    return "{:.10f}".format(a)


class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        if len(points) == 1:
            return 1
        # 그래프는 y = ax + b 로 표현됨.
        # a = (y2 - y1) / (x2 - x1)
        # b = y1 - ax1
        # 두번 탐색을 안하기 위해서 그룹핑이 필요.
        # 적어도 O(n^2) 이 필요함.

        # === 알고리즘 ===#
        # 점 두개 선택
        # - 방정식 계산
        # - funcs{방정식} += 1
        # 가장 큰 값 반환.
        equations = {}
        x_ortho = {}
        y_ortho = {}
        for i in range(len(points)):
            x1, y1 = points[i]
            for j in range(len(points)):
                if i == j:
                    continue
                x2, y2 = points[j]
                # 수직인 경우
                if x2 == x1 or y2 == y1:
                    if x2 == x1:
                        if x2 in x_ortho:
                            x_ortho[x2] += 1
                        else:
                            x_ortho[x2] = 1
                    if y2 == y1:
                        if y2 in y_ortho:
                            y_ortho[y2] += 1
                        else:
                            y_ortho[y2] = 1
                else:
                    a = (y2 - y1) / (x2 - x1)
                    b = y1 - a*x1
                    a = toto(a)
                    b = toto(b)
                    if (a, b) in equations:
                        equations[(a, b)] += 1
                    else:
                        equations[(a, b)] = 1
        # print(equations)
        k = max(list(equations.values()) +
                list(y_ortho. values())+list(x_ortho.values()))
        # print(equations)
        # print(y_ortho)
        # print(x_ortho)
        for i in range(k):
            if i * (i-1) == k:
                return i
        return k


tcs = [
    [[1, 1], [2, 2], [3, 3]],  # 3
    [[1, 1], [3, 2], [5, 3], [4, 1], [2, 3], [1, 4]],  # 4
    [[1, 0], [0, 0]],  # 2
    [[0, 1], [0, 0]],  # 2
    [[-6, -1], [3, 1], [12, 3]],  # 3
]
for tc in tcs:
    print(Solution().maxPoints(tc))
