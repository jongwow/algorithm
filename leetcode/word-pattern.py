
class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split(" ")
        if len(words) != len(pattern):
            return False

        pass

    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split(" ")
        if len(words) != len(pattern):
            return False
        dict1, dict2 = {}, {}
        i = 0
        while i < len(words):
            c, w = pattern[i], words[i]
            if c in dict1 and dict1[c] != w:
                return False
            elif not c in dict1 and w in dict2:
                return False
            else:
                dict1[c], dict2[w] = w, c
            i += 1
        return True


tcs = [
    ["abba", "dog cat cat dog"],
    ["abba", "dog cat cat fish"],
    ["aaaa", "dog cat cat dog"]
]

for tc in tcs:
    ans = Solution().wordPattern(tc[0], tc[1])
    print(ans)
