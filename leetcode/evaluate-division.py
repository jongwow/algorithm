from typing import List
from collections import deque


class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        # make dictionary
        dicts = {}
        idx = 0
        while idx < len(equations):
            equation = equations[idx]
            if not equation[0] in dicts:
                dicts[equation[0]] = {}
            dicts[equation[0]][equation[0]] = 1
            dicts[equation[0]][equation[1]] = values[idx]
            if not equation[1] in dicts:
                dicts[equation[1]] = {}
            dicts[equation[1]][equation[0]] = 1 / values[idx]
            idx += 1

        answers = []
        for query in queries:
            visited = {}

            start = query[0]
            visited[start] = True
            if not start in dicts:
                answers.append(-1)
                continue
            end = query[1]
            # 시작점과 가까운 노드들 목록
            # 노드들을 순회하면서
            # - 목표노드인지 확인
            # - - 목표노드라면 지금까지 계산한 거리 반환.
            # - 그 노드의 주변 노드들을 확인.
            # - - 거리 계산
            # - -
            # - 이미 방문한 노드가 아니라면 넣어
            candidates = deque()
            candidates.append((start, 1))
            found = False
            while len(candidates):
                candidate, expected_cost = candidates.popleft()
                if candidate == end:
                    found = True
                    answers.append(expected_cost)
                    break
                if not candidate in dicts:
                    continue
                for new_candidate in dicts[candidate]:
                    if not new_candidate in visited:
                        visited[new_candidate] = True
                        candidates.append(
                            (new_candidate, expected_cost*dicts[candidate][new_candidate]))
            if not found:
                answers.append(-1)
        return answers


ans = Solution().calcEquation(equations=[["a", "b"], ["b", "c"]], values=[
    2.0, 3.0], queries=[["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]])

print(ans)
