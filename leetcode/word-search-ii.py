from typing import List, Dict
from collections import defaultdict


class Solution:

    def findWords1(self, board: List[List[str]], words: List[str]) -> List[str]:
        def dfs(b, w, idx, r, c, visited):
            if idx == len(w):
                return True
            if r < 0 or r >= len(board) or c < 0 or c >= len(board[r]) or (r, c) in visited or board[r][c] != w[idx]:
                return False
            visited.add((r, c))
            found = (
                dfs(b, w, idx+1, r-1, c, visited) or
                dfs(b, w, idx+1, r+1, c, visited) or
                dfs(b, w, idx+1, r, c-1, visited) or
                dfs(b, w, idx+1, r, c+1, visited)
            )
            visited.remove((r, c))
            return found

        def find(b, w):
            for r in range(len(board)):
                for c in range(len(board[r])):
                    if board[r][c] == w[0] and dfs(board, w, 0, r, c, set()):
                        return True
            return False

        results = []
        for word in words:
            if find(board, word):
                results.append(word)
        return results

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        class TrieNode:
            def __init__(self):
                self.children = {}
                self.word = None

        class Trie:
            def __init__(self):
                self.root = TrieNode()

            def insert(self, word) -> None:
                current = self.root
                for ch in word:
                    if not ch in current.children:
                        current.children[ch] = TrieNode()
                    current = current.children[ch]
                current.word = word

        def dfs(board, node, r, c, result):
            if node.word:
                result.add(node.word)
            if r < 0 or r >= len(board) or c < 0 or c >= len(board[r]) or board[r][c] not in node.children:
                return
            firstCh = board[r][c]
            board[r][c] = '#'
            nextNode = node.children[firstCh]
            for nextR, nextC in [(r-1, c), (r+1, c), (r, c+1), (r, c-1)]:
                dfs(board, nextNode, nextR, nextC, result)

            board[r][c] = firstCh
        trie = Trie()
        for word in words:
            trie.insert(word)
        result = set()
        for r in range(len(board)):
            for c in range(len(board[r])):
                if board[r][c] in trie.root.children:
                    dfs(board, trie.root, r, c, result)
        return list(result)


tcs = [
    [[["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"],
        ["i", "f", "l", "v"]], ["oath", "pea", "eat", "rain"]],
    [[["a", "a"]], ["aaa"]],
]

for tc in tcs:
    board, words = tc
    ans = Solution().findWords(board, words)
    print(ans)
