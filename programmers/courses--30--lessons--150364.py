class node:
    def __init__(self, idx, parent=None):
        self.idx = idx
        self.children = []
        self.roadChildIndex = 0
        self.parent = parent
        self.value = 0

    def addChild(self, child):
        self.children.append(child)

    def sort(self):
        self.children.sort()

    def nextRoad(self):
        if self.roadChildIndex == len(self.children):
            self.roadChildIndex = 1
        else:
            self.roadChildIndex += 1


def combination_sum(nums, target):
    result = []

    def dfs(path, total):
        if total == target:
            result.append(path)
            return
        if total > target:
            return
        for num in nums:
            dfs(path + [num], total + num)

    dfs([], 0)
    return result


def solution(edges, target):
    graphs = {}
    max_index = 1
    for edge in edges:
        start_idx, end_idx = edge
        if start_idx in graphs:
            start_node = graphs[start_idx]
        else:
            start_node = node(start_idx, )
            graphs[start_idx] = start_node
        if end_idx in graphs:
            end_node = graphs[end_idx]
        else:
            end_node = node(end_idx, start_node)
            graphs[end_idx] = end_node

        start_node.addChild(end_node.idx)
        max_index = max([max_index, start_idx, end_idx])

    leaf_nodes = []
    for i in range(1, max_index):
        graphs[i].sort()
        if len(graphs[i].children):
            leaf_nodes.append(i)
    for i in range(1, max_index):
        print(graphs[i].idx)
        for cni in graphs[i].children:
            print('---', graphs[cni].idx)
    answer = []
    target_sum = sum(target)

    # leaf_node 의 sum 만큼 무작정 combination 후 사전정렬해서 무작위 도입
    # -> 시간이 오래걸릴 듯
    # -> 그래도 해봐야지
    # current_node 에 연결된 노드들과, 현재 길의 index 를 알면
    # - 번호 순서대로 순회 가능 (circle)
    #
    return answer


tcs = [
    ([[2, 4], [1, 2], [6, 8], [1, 3], [5, 7], [2, 5], [3, 6], [6, 10],
     [6, 9]], [0, 0, 0, 3, 0, 0, 5, 1, 2, 3], [1, 1, 2, 2, 2, 3, 3])
]

# for tc in tcs:
#     print(solution(tc[0], tc[1]), tc[2])

print(combination_sum([1, 2, 3], 7))
