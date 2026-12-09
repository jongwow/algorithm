import heapq


def solution(n, paths, gates, summits):
    nodes = {}
    for i, j, w in paths:
        if not (i in nodes):
            nodes[i] = []
        if not (j in nodes):
            nodes[j] = []
        nodes[i].append((j, w))
        nodes[j].append((i, w))
        
    intensity = [float('inf')] * (n+1)
    is_gate = set(gates)
    is_summit = set(summits)
    
    queue = [] # 경로 초기화
    for gate in gates:
        intensity[gate] = 0
        heapq.heappush(queue, (0, gate)) 
    
    while len(queue) != 0:
        intense, node = heapq.heappop(queue)
        if node in is_summit or intense > intensity[node]: # 꼭대기이거나, 더 intensity 더 높은 경로라면
            continue # 안감
        
        for adj, w in nodes[node]: # 연결된 노드를 순회하면서
            new_intense = max(intense, w) # 더 인텐스가 높은걸 찾고
            if new_intense < intensity[adj] and adj not in is_gate: # 인텐스가 더 낮고, 게이트가 아니면
                intensity[adj] = new_intense # adj 의 intensity 갱신
                heapq.heappush(queue, (new_intense, adj)) 
    
    result = [0, float('inf')]
    for summit in sorted(summits):
        if intensity[summit] < result[1]:   
            result = [summit, intensity[summit]]
        
    return result