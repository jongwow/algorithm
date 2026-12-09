class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        _map = {}
        _seen = {}
        i = 0
        while i < len(s):
            if s[i] not in _map:
                if t[i] in _seen:
                    return False
                _map[s[i]] = t[i]
                _seen[t[i]] = s[i]
                i += 1
                continue
            if s[i] in _map and _map[s[i]] == t[i]:
                i += 1
                continue
            if s[i] in _map and _map[s[i]] != t[i]:
                return False
        return True


tcs = [
    # ("egg", "add"),
    # ("foo", "bar"),
    # ("paper", "title"),
    ("badc", "baba")
]

for tc in tcs:
    print(Solution().isIsomorphic(tc[0], tc[1]))
