def solution(storage, requests):
    N = len(storage)
    M = len(storage[0])
    OUTSIDE = '_'
    TOBE_OUTSIDE = '-'
    EMPTY = ' '

    def forkLift(type):
        cnt = 0
        candidates = []
        for r in range(N):  # Caching 가능
            for c in range(M):
                if storage[r][c] == type:
                    candidates.append((r, c))
        marked = []
        for candidate in candidates:
            r, c = candidate
            flag = False
            queue = []
            queue.append((r, c))
            while len(queue) != 0:
                currentR, currentC = queue.pop()
                for d in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nextR = currentR+d[0]
                    nextC = currentC+d[1]
                    if nextR == -1 or nextR == N or nextC == -1 or nextC == M:
                        flag = True
                        break
                    if storage[nextR][nextC] == OUTSIDE:
                        flag = True
                        break
                    if storage[nextR][nextC] == EMPTY:
                        queue.append((nextR, nextC))
                if flag:
                    break
            if flag:
                storage[r] = storage[r][:c] + TOBE_OUTSIDE + storage[r][c+1:]
                marked.append((r, c))
                cnt += 1
        for m in marked:
            r, c = m
            storage[r] = storage[r][:c] + OUTSIDE + storage[r][c+1:]
        return cnt

    def crane(type):
        cnt = 0
        for r in range(N):
            for c in range(M):
                if storage[r][c] == type:
                    storage[r] = storage[r][:c] + EMPTY + storage[r][c+1:]
                    cnt += 1
        return cnt
    remains = M*N
    for request in requests:
        if len(request) == 1:
            remains -= forkLift(request[0])
        else:
            remains -= crane(request[0])
        print(storage)
    # print(storage)
    return remains


# 25 + 5 + 10
def solution(storage, requests):
    indexes = {}  # storage 를 순회하면서 key: [(r, c), ...]
    visited = [[-1 for _ in range(len(storage[0]))]
               for _ in range(len(storage))]  # BFS 용

    N = len(storage)
    M = len(storage[0])
    OUTSIDE = 1
    EMPTY = 2
    # Indexing
    for r in range(N):
        for c in range(M):
            if storage[r][c] in indexes:
                indexes[storage[r][c]].append((r, c))
            else:
                indexes[storage[r][c]] = []
                indexes[storage[r][c]].append((r, c))

    def forkLift(type):
        if not (type in indexes):
            return 0
        visitedIndexes = []
        newIndexes = []

        for candidate in indexes[type]:
            bfs = [[-1 for _ in range(len(storage[0]))]
                   for _ in range(len(storage))]  # BFS 용
            r, c = candidate
            isVisitable = False
            queue = []
            queue.append((r, c))
            while len(queue) != 0:
                currentR, currentC = queue.pop()
                for d in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    nextR = currentR+d[0]
                    nextC = currentC+d[1]
                    if nextR == -1 or nextR == N or nextC == -1 or nextC == M:
                        isVisitable = True
                        break
                    if visited[nextR][nextC] == OUTSIDE:
                        isVisitable = True
                        break
                    if visited[nextR][nextC] == EMPTY and bfs[nextR][nextC] != 0:
                        bfs[nextR][nextC] = 0
                        queue.append((nextR, nextC))
                if isVisitable:
                    break
            if isVisitable:
                visitedIndexes.append((r, c))
            else:
                newIndexes.append((r, c))
        for index in visitedIndexes:
            r, c = index
            visited[r][c] = OUTSIDE
        indexes[type] = newIndexes
        return len(visitedIndexes)

    def crane(type):
        if not (type in indexes):
            return 0
        ret = len(indexes[type])
        for index in indexes[type]:
            r, c = index
            visited[r][c] = EMPTY
        indexes[type] = []
        return ret
    remains = M*N
    for request in requests:
        if len(request) == 1:
            remains -= forkLift(request[0])
        else:
            remains -= crane(request[0])
        print(visited)
    return remains


tcs = [
    (["AZWQY", "CAABX", "BBDDA", "ACACA"], ["A", "BB", "A"]),
    (["HAH", "HBH", "HHH", "HAH", "HBH"], ["C", "B", "B", "B", "B", "H"])
]

for tc in tcs:
    ans = solution(tc[0], tc[1])
    print(ans)
