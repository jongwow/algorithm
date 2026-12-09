from collections import defaultdict, deque

# t/o


def solution(nodes, edges):
    # 몇개의 트리가 있는지 대충 묶기.
    # 하나의 트리에 대해서,
    # - 아무곳이나 시작점.
    # - - 그걸 루트로 정의했을 때, 홀짝트리인지 역홀짝트리인지 계산
    # - 순회
    # 순회

    # 홀짝트리인지, 역홀짝 트리인지 어떻게 계산할 수 있을까?
    # solve
    # - if value 홀수: 간선수 홀수면 check홀짝트리(하위노드들) OR 간선수 짝수면 check역홀짝(하위노드들)
    # - if value 짝수: 간선수 짝수면 check홀짝트리(하위노드들) OR 간선수 홀수면 check역홀짝(하위노드들)

    # check홀짝트리
    # - 내 value 홀수 && 내 간선 수 홀수 && check홀짝트리(하위노드들)
    # - 내 value 짝수 && 내 간선 수 짝서 && check홀짝트리(하위노드들)

    # check역홀짝
    # - 내 value 홀수 && 내 간선 수 짝수 && check역홀짝(하위노드들)
    # - 내 value 짝수 && 내 간선 수 홀수 && check역홀짝(하위노드들)
    ODD_NODE = 1
    EVEN_NODE = 2
    REV_OOD_NODE = 3
    REV_EVEN_NODE = 4
    nMap = {}
    nMapType = {}
    nMapCount = {}
    for edge in edges:
        left = edge[0]
        right = edge[1]
        if not (left in nMap):
            nMap[left] = {}
            nMapCount[left] = 0
            if left % 2 == 0:
                nMapType[left] = EVEN_NODE
            else:
                nMapType[left] = REV_OOD_NODE
        nMap[left][right] = True
        nMapCount[left] += 1
        if left % 2 == 0:
            if nMapCount[left] % 2 == 0:
                nMapType[left] = EVEN_NODE
            else:
                nMapType[left] = REV_EVEN_NODE
        else:
            if nMapCount[left] % 2 == 0:
                nMapType[left] = REV_OOD_NODE
            else:
                nMapType[left] = ODD_NODE

        if not (right in nMap):
            nMap[right] = {}
            nMapCount[right] = 0
            if right % 2 == 0:
                nMapType[right] = EVEN_NODE
            else:
                nMapType[right] = REV_OOD_NODE
        nMap[right][left] = True
        nMapCount[right] += 1
        if right % 2 == 0:
            if nMapCount[right] % 2 == 0:
                nMapType[right] = EVEN_NODE
            else:
                nMapType[right] = REV_EVEN_NODE
        else:
            if nMapCount[right] % 2 == 0:
                nMapType[right] = REV_OOD_NODE
            else:
                nMapType[right] = ODD_NODE

    visitedGroup = {}
    groupIndex = 0
    groups = []
    for node in nodes:
        if node in visitedGroup:
            continue
        groups.append([])
        queue = []
        queue.append(node)
        while len(queue) != 0:
            currentNode = queue.pop()
            groups[groupIndex].append(currentNode)
            visitedGroup[currentNode] = groupIndex
            if not (currentNode in nMap):
                continue
            for adj in nMap[currentNode].keys():
                if not (adj in visitedGroup):
                    queue.append(adj)
        groupIndex += 1

    typeACount = 0
    for group in groups:
        for node in group:
            print(node)
            # if node % 2 == 1 and nMapCount[node] %

    # 홀짝트리인지, 역홀짝 트리인지 어떻게 계산할 수 있을까?
    # solve
    # - if value 홀수: 간선수 홀수면 check홀짝트리(하위노드들) OR 간선수 짝수면 check역홀짝(하위노드들)
    # - if value 짝수: 간선수 짝수면 check홀짝트리(하위노드들) OR 간선수 홀수면 check역홀짝(하위노드들)

    # check홀짝트리
    # - 내 value 홀수 && 내 간선 수 홀수 && check홀짝트리(하위노드들)
    # - 내 value 짝수 && 내 간선 수 짝서 && check홀짝트리(하위노드들)

    # check역홀짝
    # - 내 value 홀수 && 내 간선 수 짝수 && check역홀짝(하위노드들)
    # - 내 value 짝수 && 내 간선 수 홀수 && check역홀짝(하위노드들)
    answer = []
    return answer
# 02:00:00


def solution(nodes, edges):
    ODD_NODE = 1
    EVEN_NODE = 2
    REV_OOD_NODE = 3
    REV_EVEN_NODE = 4
    nMap = {}
    nMapType = {}
    nMapCount = {}
    for node in nodes:
        nMap[node] = {}
        nMapType[node] = 0
        nMapCount[node] = 0
    for edge in edges:
        left = edge[0]
        right = edge[1]
        nMap[left][right] = True
        nMapCount[left] += 1
        if left % 2 == 0:
            if nMapCount[left] % 2 == 0:
                nMapType[left] = EVEN_NODE
            else:
                nMapType[left] = REV_EVEN_NODE
        else:
            if nMapCount[left] % 2 == 0:
                nMapType[left] = REV_OOD_NODE
            else:
                nMapType[left] = ODD_NODE

        nMap[right][left] = True
        nMapCount[right] += 1
        if right % 2 == 0:
            if nMapCount[right] % 2 == 0:
                nMapType[right] = EVEN_NODE
            else:
                nMapType[right] = REV_EVEN_NODE
        else:
            if nMapCount[right] % 2 == 0:
                nMapType[right] = REV_OOD_NODE
            else:
                nMapType[right] = ODD_NODE

    visitedGroup = {}
    groupIndex = 0
    groups = []
    for node in nodes:
        if node in visitedGroup:
            continue
        groups.append([])
        queue = []
        queue.append(node)
        while len(queue) != 0:
            currentNode = queue.pop()
            groups[groupIndex].append(currentNode)
            visitedGroup[currentNode] = groupIndex
            if not (currentNode in nMap):
                continue
            for adj in nMap[currentNode].keys():
                if not (adj in visitedGroup):
                    queue.append(adj)
        groupIndex += 1

    for group in groups:
        visitedNodes = {}
        for node in group:
            print(node)
            adjs = []
            adjs.append(node)
            while len(adjs) == 0:
                adj = adjs.pop()
            if nMapType[node] == ODD_NODE or nMapType[node] == EVEN_NODE:
                adjCnt = 0
                for adj in nMap[node].keys():
                    if not (adj in visitedNodes):
                        adjCnt += 1
                        adjs.append(adj)

                # 홀짝트리인지, 역홀짝 트리인지 어떻게 계산할 수 있을까?
                # solve
                # - if value 홀수: 간선수 홀수면 check홀짝트리(하위노드들) OR 간선수 짝수면 check역홀짝(하위노드들)
                # - if value 짝수: 간선수 짝수면 check홀짝트리(하위노드들) OR 간선수 홀수면 check역홀짝(하위노드들)

                # check홀짝트리
                # - 내 value 홀수 && 내 간선 수 홀수 && check홀짝트리(하위노드들)
                # - 내 value 짝수 && 내 간선 수 짝서 && check홀짝트리(하위노드들)

                # check역홀짝
                # - 내 value 홀수 && 내 간선 수 짝수 && check역홀짝(하위노드들)
                # - 내 value 짝수 && 내 간선 수 홀수 && check역홀짝(하위노드들)
    answer = []
    return answer
# 02:00:00


def solution(nodes, edges):
    nMap = {}
    for node in nodes:
        nMap[node] = {}
    for edge in edges:
        left = edge[0]
        right = edge[1]
        nMap[left][right] = True
        nMap[right][left] = True

    typeACnt = 0
    typeBCnt = 0
    for startNode in nodes:
        visitedNodesInCurrentGroup = {}
        queue = []
        inProgressType = ''
        queue.append(startNode)
        while len(queue) != 0:
            currentNode = queue.pop()
            visitedNodesInCurrentGroup[currentNode] = True
            adjCnt = 0
            if not (currentNode in nMap):
                continue
            for adj in nMap[currentNode].keys():
                if not (adj in visitedNodesInCurrentGroup):
                    queue.append(adj)
                    adjCnt += 1
            if (inProgressType == '' or inProgressType == 'A') and ((currentNode % 2 == 0 and adjCnt % 2 == 0) or (currentNode % 2 == 1 and adjCnt % 2 == 1)):
                inProgressType = 'A'
            elif (inProgressType == '' or inProgressType == 'B') and ((currentNode % 2 == 0 and adjCnt % 2 == 1) or (currentNode % 2 == 1 and adjCnt % 2 == 0)):
                inProgressType = 'B'
            else:
                inProgressType = 'NO'
                break

        if inProgressType == 'A':
            typeACnt += 1
        elif inProgressType == 'B':
            typeBCnt += 1
        else:
            continue
    return [typeACnt, typeBCnt]


def solution(nodes, edges):
    nMap = defaultdict(set)

    for left, right in edges:
        nMap[left].add(right)
        nMap[right].add(left)

    typeACnt = 0
    typeBCnt = 0
    checkNodes = {}
    for startNode in nodes:
        queue = deque([startNode])
        inProgressType = ''
        visited = set()
        while len(queue) != 0:
            currentNode = queue.pop()
            visited.add(currentNode)
            adjCnt = 0
            if not (currentNode in nMap):
                continue
            for adj in nMap[currentNode]:
                if not (adj in visited):
                    queue.append(adj)
                    adjCnt += 1
            if (inProgressType == '' or inProgressType == 'A') and ((currentNode % 2 == 0 and adjCnt % 2 == 0) or (currentNode % 2 == 1 and adjCnt % 2 == 1)):
                inProgressType = 'A'
            elif (inProgressType == '' or inProgressType == 'B') and ((currentNode % 2 == 0 and adjCnt % 2 == 1) or (currentNode % 2 == 1 and adjCnt % 2 == 0)):
                inProgressType = 'B'
            else:
                inProgressType = 'NO'
                break
        # print(startNode, visited, inProgressType)
        if inProgressType == 'A':
            typeACnt += 1
        elif inProgressType == 'B':
            typeBCnt += 1
        elif inProgressType == '':
            typeACnt += 1
        else:
            continue
    return [typeACnt, typeBCnt]


tcs = [
    ([11, 9, 3, 2, 4, 6], [[9, 11], [2, 3], [6, 3], [3, 4]]),
    ([9, 15, 14, 7, 6, 1, 2, 4, 5, 11, 8, 10], [
     [5, 14], [1, 4], [9, 11], [2, 15], [2, 5], [9, 7], [8, 1], [6, 4]])
]
for tc in tcs:
    ans = solution(tc[0], tc[1])
    print(ans)
