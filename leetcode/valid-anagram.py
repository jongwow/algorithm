class Solution:
    def isAnagram1(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        b = {}
        i = 0
        while i < len(t):
            if t[i] in b:
                b[t[i]] += 1
            else:
                b[t[i]] = 1
            i += 1
        while i > 0:
            i -= 1
            if s[i] in b and b[s[i]] > 0:
                b[s[i]] -= 1
            else:
                return False
        return True


# a = Solution().isAnagram("anagram", "nagaram")
a = Solution().isAnagram("rat", "car")
a = Solution().isAnagram("rat", "cat")
print(a)
