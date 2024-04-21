"""
# Definition for a Node.
"""


from typing import Optional
from collections import deque


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if node is None:
            return None
        visited = {}
        queue = deque()
        queue.append(node)
        while len(queue):
            current = queue.popleft()
            visited[current.val] = Node(current.val)
            for adj in current.neighbors:
                if adj.val in visited:
                    continue
                queue.append(adj)
        queue = deque()
        queue.append(node)
        new_visited = {}
        while len(queue):
            current = queue.popleft()
            new_visited[current.val] = True
            new_node = visited[current.val]
            new_neighbors = []
            for adj in current.neighbors:
                new_neighbors.append(visited[adj.val])
                if not (adj.val in new_visited):
                    queue.append(adj)
            new_node.neighbors = new_neighbors
        return visited[1]
