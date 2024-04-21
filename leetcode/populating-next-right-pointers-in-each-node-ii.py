
from collections import deque


class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


class Solution:
    def connectV1(self, root: 'Node') -> 'Node':
        if root == None:
            return root
        inQ = deque([root])
        Q = deque([inQ])
        while len(Q) > 0:
            currentQ = Q.popleft()
            nQ = deque([])
            while len(currentQ) > 0:
                current = currentQ.popleft()
                if current.left:
                    nQ.append(current.left)
                if current.right:
                    nQ.append(current.right)
            if len(nQ) > 0:
                Q.append(nQ)
        # WIP
        return root

    def connect(self, root: 'Node') -> 'Node':
        def connecting(node):
            if not node:
                return None
            cursor = node.next
            while cursor:
                if cursor.left:
                    cursor = cursor.left
                    break
                if cursor.right:
                    cursor = cursor.right
                    break
                cursor = cursor.next
            if node.right:
                node.right.next = cursor
            if node.left:
                node.left.next = node.right if node.right else cursor

            connecting(node.right)
            connecting(node.left)
            return node

        return connecting(root)

    def connectV3(self, root: 'Node') -> 'Node':
        if root is None:
            return root

        def connecting(node, right):
            if node is None and right is None:
                return
            if node is None and right is not None:
                connecting(right.left, right.right)
                return
            if node is not None and right is None:
                connecting(node.left, node.right)
                return
            if node is not None and right is not None:
                node.next = right

            if right is not None:
                connecting(node.left, right.right)
                connecting(node.left, right.left)
            connecting(node.left, node.right)
            if right is not None:
                connecting(node.right, right.right)
                connecting(node.right, right.left)
                connecting(right.left, right.right)
        connecting(root.left, root.right)
        return root

    def connectV2(self, root: 'Node') -> 'Node':
        if root is None:
            return root

        def connecting(node, right):
            if node is None:
                return
            node.next = right

            if node.right is not None:
                connecting(node.left, node.right)
            else:
                if right is None:
                    return
                if right.left is not None:
                    connecting(node.left, right.left)
                else:  # right.left is None
                    connecting(node.left, right.right)
            if right is None:
                return
            if right.left is not None:
                connecting(node.right, right.left)
            else:
                connecting(node.right, right.right)
        connecting(root.left, root.right)
        return root
