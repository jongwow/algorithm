from typing import List
from collections import deque


class Solution:
    def dist(self, a: str, b: str) -> int:
        cnt = 0
        for idx in range(len(a)):
            if a[idx] != b[idx]:
                cnt += 1
        return cnt

    def ladderLengthV1(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # 단어를 노드라 가정. 각 단어들간의 길이를 측정.
        # 1씩 건너간다
        candidates = deque()
        candidates.append((beginWord, 0))
        visited = {}
        while len(candidates):
            current, cost = candidates.popleft()
            if current == endWord:
                return cost+1
            for word in wordList:
                if word in visited:
                    continue
                if self.dist(current, word) != 1:
                    continue
                visited[word] = 1
                candidates.append((word, cost+1))
        return 0

    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # 단어를 노드라 가정. 각 단어들간의 길이를 측정.
        # 1씩 건너간다
        candidates = deque()
        candidates.append((beginWord, 0))
        wordDict = {}
        for word in wordList:
            wordDict[word] = True
        while len(candidates):
            current, cost = candidates.popleft()
            if current == endWord:
                return cost+1
            for idx in range(len(beginWord)):
                for chI in range(ord('a'), ord('z')+1):
                    chC = chr(chI)
                    # print(chC)
                    candidate = current[:idx] + chC + current[idx+1:]
                    if candidate == beginWord:
                        continue
                    if candidate in wordDict:
                        print(candidate)
                        candidates.append((candidate, cost+1))
                        del wordDict[candidate]
        return 0


tcs = [
    # ["hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]],
    ["ymain", "oecij", ["ymann", "yycrj", "oecij", "ymcnj", "yzcrj",
                        "yycij", "xecij", "yecij", "ymanj", "yzcnj", "ymain"]]
]
for tc in tcs:
    ans = Solution().ladderLength(tc[0], tc[1], tc[2])
    print(ans)
