from typing import List


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # initialize adj
        adj = {}
        for i in range(numCourses):
            adj[i] = {}
        for prerequisite in prerequisites:
            u, v = prerequisite  # to take course "u", have to first take course "v"
            adj[v][u] = True
        visited = [False for _ in range(numCourses)]
        order = []

        def dfs(here):
            visited[here] = True
            for there in adj[here]:
                if not visited[there]:
                    dfs(there)
            order.append(here)

        for here in adj:
            if not visited[here]:
                dfs(here)

        order.reverse()

        # DAG check
        for i in range(numCourses):
            for j in range(i+1, numCourses):
                if order[i] in adj[order[j]]:
                    return []
        return order

    def findOrderV1(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # initialize adj
        # adj = [[0 for _ in range(numCourses)] for _ in range(numCourses)]
        adj = {}
        for prerequisite in prerequisites:
            u, v = prerequisite  # to take course "u", have to first take course "v"
            if not (v in adj):
                adj[v] = []
            adj[v].append(u)
        visited = [False for _ in range(numCourses)]
        order = []

        # solve it
        # 1. dfsAll() 을 수행하면서 dfs() 가 종료할 때마다 현재의 정점의 번호를 기록.
        # 2. dfsAll()이 종료한 뒤 기록된 순서를 뒤집으면 위상 정렬 결과.
        # 3. 만약 DAG 가 아니라면(cycle이 있다면) [] 을 반환하기
        def dfs(here):
            visited[here] = True
            print(f'DFS visit {here}')
            if here in adj:
                for there in adj[here]:
                    if not visited[there]:
                        dfs(there)

            order.append(here)

        # dfsAll
        for here in adj:
            if not visited[here]:
                dfs(here)

        # fill empty
        for i in range(numCourses):
            if not i in adj and not visited[i]:
                order.append(i)
        # reverse it
        order.reverse()

        # DAG check
        for i in range(numCourses):
            for j in range(i+1, numCourses):
                if order[j] in adj and order[i] in adj[order[j]]:
                    return []
        return order


tc1 = [2, [[1, 0]]]
tc2 = [4, [[1, 0], [2, 0], [3, 1], [3, 2]]]
tc3 = [1, []]
tc4 = [2, [[0, 1], [1, 0]]]
tc5 = [3, [[1, 0], [0, 2], [2, 1]]]
tcs = [
    tc1,
    tc2,
    tc3,
    tc4,
    tc5
]


for tc in tcs:
    ans = Solution().findOrder(tc[0], tc[1])
    print(ans)
