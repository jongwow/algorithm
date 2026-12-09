class Solution:
    def reverseWords(self, s: str) -> str:
        s1 = []
        s2 = []
        idx = 0
        while idx < len(s):
            if s[idx] == ' ':
                idx += 1
                continue
            s1.append(s[idx])

            idx += 1

        pass

    def reverseWordsV1(self, s: str) -> str:
        # Time taken: 6 m 10 s
        ss = list(filter(lambda x: x != '', map(
            lambda x: x.strip(), s.split(" "))))
        ss.reverse()
        return " ".join(ss)


tcs = [
    "the sky is blue",
    "   hello world   "
]
for tc in tcs:
    ans = Solution().reverseWords(tc)
    print(ans)
