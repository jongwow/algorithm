from typing import List


class Trie:
    def __init__(self) -> None:
        self.children = {}
        self.exist = False
        return

    def addWord(self, word: str):
        if len(word) == 0:
            self.exist = True
            return
        ch = word[0]
        if not ch in self.children:
            self.children[ch] = Trie()
        self.children[ch].addWord(word[1:])
        return

    def search(self, word: str) -> bool:
        if len(word) == 0:
            return self.exist
        ch = word[0]
        if ch == '.':
            children = self.children.keys()
            res = False
            for child in children:
                res = res or self.children[child].search(word[1:])
            return res
        else:
            if not ch in self.children:
                return False
            else:
                return self.children[ch].search(word[1:])


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs) == 1:
            return strs[0]
        m = -1
        for ci in range(len(strs[0])):
            c = strs[0][ci]
            for j in range(1, len(strs)):
                if len(strs[j]) == ci:
                    return strs[0][:ci]
                if c != strs[j][ci]:
                    return strs[0][:ci]
                m += 1
        if m < 0:
            return ""
        return strs[0][:m+1]


tcs = [
    ["c", "c"],
    ["a"],
    ["flower", "flow", "flight"],
    ["dog", "racecar", "car"],
    ["flower", "flower", "flower", "flower"],
]

for tc in tcs:
    print(Solution().longestCommonPrefix(tc))
