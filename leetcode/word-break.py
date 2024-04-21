from typing import List


class Trie:
    def __init__(self) -> None:
        self.chars = {}
        self.exist = False
        pass

    def insert(self, word: str) -> None:
        # base case
        if len(word) == 0:
            self.exist = True
            return
        # recursive
        firstCh = word[0]
        if firstCh in self.chars:
            return self.chars[firstCh].insert(word[1:])
        else:
            self.chars[firstCh] = Trie()  # register
            return self.chars[firstCh].insert(word[1:])

    def search(self, word: str) -> bool:
        # base case
        if len(word) == 0:
            return self.exist
        # recursive
        firstCh = word[0]
        if firstCh in self.chars:
            return self.chars[firstCh].search(word[1:])
        else:
            return False

    def traverse(self, word: str, dicts: List[str]) -> bool:
        # base case
        if len(word) == 0:
            return dicts
        # recursive
        firstCh = word[0]
        if firstCh in self.chars:
            if self.chars[firstCh].exist:
                dicts.append(word[1:])
            return self.chars[firstCh].traverse(word[1:], dicts)
        else:
            return dicts


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        done = {}

        def loop(st):
            if len(st) == 0:
                return True
            if st in done:
                print('early')
                return False
            # wordDict 에 있는 단어들 길이만큼, s 를 잘라서 비교
            for word in wordDict:
                if word == st[:len(word)]:
                    if loop(st[len(word):]):
                        return True
            done[s] = True
            return False
        return loop(s)

    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        done = {}

        def loop(st: str, idx=0) -> bool:
            if idx in done:
                return done[idx]
            if idx == len(st):
                return True
            for word in wordDict:
                pos = s.find(word, idx)
                if pos == idx:
                    if loop(st, idx + len(word)):
                        return True
            done[idx] = False
            return False
        return loop(s)


tcs = [
    ["leetcode", ["leet", "code"]],
    ["applepenapple",  ["apple", "pen"]],
    ["catsandog", ["cats", "dog", "sand", "and", "cat"]],
    ["aaaaaaaaaaaaaaaab", ["a", "aa", "aaa", "aaaa", "aaaaaa"]],
    ["aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaab", [
        "a", "aa", "aaa", "aaaa", "aaaaa", "aaaaaa", "aaaaaaa", "aaaaaaaa", "aaaaaaaaa", "aaaaaaaaaa"]]
]
for tc in tcs:
    print(Solution().wordBreak(tc[0], tc[1]))
