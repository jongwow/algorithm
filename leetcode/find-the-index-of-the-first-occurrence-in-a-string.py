class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        i = 0
        j = 0
        while j < len(needle) and i < len(haystack):
            # print(i, j)
            if haystack[i] == needle[j]:
                j += 1
                i += 1
            else:
                i -= j
                i += 1
                j = 0
            if j == len(needle):
                return i - j
        return -1


tcs = [
    ("sadbutsad", "sad"),
    ("leetcode", "leeto")
]
for tc in tcs:
    print(Solution().strStr(tc[0], tc[1]))
