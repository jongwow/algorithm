from typing import List
from collections import deque


class Solution:

    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        counts = [0] * numCourses
        answer = []
        for p in prerequisites:
            course = p[0]
            prerequisite = p[1]
            adj[prerequisite].append(course)
            counts[course] += 1
        queue = deque()

        for i in range(numCourses):
            if counts[i] == 0:
                queue.append(i)

        while queue:
            course = queue.popleft()
            answer.append(course)

            for next_course in adj[course]:
                counts[next_course] -= 1
                if counts[next_course] == 0:
                    queue.append(next_course)
        return len(answer) == numCourses

    def canFinishWrong(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        m = [[0 for _ in range(numCourses)] for _ in range(numCourses)]
        # m[0][1] => 0에서 1까지 가는 길이 존재한다.
        for p in prerequisites:
            m[p[0]][p[1]] = 1
        for y in range(numCourses):
            for x in range(numCourses):
                if m[y][x]:
                    cycle = True
                    candidates = []
                    for c in range(numCourses):
                        if c == x:
                            continue
                        if m[x][c] == 0:
                            cycle = False
                            break
                        else:
                            candidates.append(c)
                    while len(candidates) > 0:
                        candidates

        pass

    def canFinishv1(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # prerequisites 순회하면서
        # p[1] - p[0] => 당장 수강 가능
        # p[0] 들 중 p[1]이 당장 수강 가능한애면 수강 가능

        PRE_COURSE = 1
        AFTER_COURSE = 0
        # p[1] 들
        candidates = {}
        constraints = {}
        shouldbezero = {}
        visited = {}
        for p in prerequisites:
            candidates[p[PRE_COURSE]] = True
            constraints[p[PRE_COURSE]] = p[AFTER_COURSE]
            shouldbezero[p[AFTER_COURSE]] = True

        for p in prerequisites:
            if p[AFTER_COURSE] in candidates:
                del candidates[p[AFTER_COURSE]]

        reachable = list(candidates.keys())
        while len(reachable) > 0:
            cursor = reachable.pop()
            visited[cursor] = True
            if cursor in shouldbezero:
                del shouldbezero[cursor]
            if cursor in constraints:
                v = constraints[cursor]
                del constraints[cursor]
                if not (v in visited):
                    reachable.append(v)
        print(shouldbezero)
        print(candidates)
        print(constraints)
        return len(shouldbezero.keys()) == 0


tcs = [
    # [2, [[1, 0]]],  # T
    # [2, [[1, 0], [0, 1]]],  # F
    # [4, [[1, 0], [2, 1]]],  # T
    # [5, [[1, 4], [2, 4], [3, 1], [3, 2]]],  # T
    [3, [[1, 0], [1, 2], [0, 1]]]

]
for tc in tcs:
    a = Solution().canFinish(tc[0], tc[1])
    print(a)
