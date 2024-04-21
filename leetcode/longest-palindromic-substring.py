from collections import deque


class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s) <= 1:
            return s
        maxLen = 1
        maxStr = s[0]
        dp = [[False for _ in range(len(s))] for _ in range(len(s))]
        for i in range(len(s)):
            dp[i][i] = True
            for j in range(i):
                if s[j] == s[i] and (i-j <= 2 or dp[j+1][i-1]):
                    dp[j][i] = True
                    if i-j+1 > maxLen:
                        maxLen = i - j + 1
                        maxStr = s[j:i+1]
        return maxStr

    def longestPalindromeV2(self, s: str) -> str:

        def solve(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                right += 1
                left -= 1
            return s[left+1:right]
        maxStr = s[0]
        for i in range(len(s) - 1):
            odd = solve(i, i)
            even = solve(i, i+1)
            if len(odd) > len(maxStr):
                maxStr = odd
            if len(even) > len(maxStr):
                maxStr = even
        return maxStr

    def longestPalindromeV1(self, s: str) -> str:
        ret = s[0]
        for left in range(len(s)):
            for right in range(len(s)-1, left-1, -1):
                if right + 1 - left < len(ret):
                    break
                st = left
                en = right
                flag = True
                while st < en:
                    if s[st] != s[en]:
                        flag = False
                        break
                    st += 1
                    en -= 1
                if flag and right + 1 - left > len(ret):
                    ret = s[left:right+1]
                    break
        return ret


tcs = [
    "aaaaaaaaa",
    "babad",  # bab, aba
    "cbbd",  # bb
    "a",  # a
    "abcba",  # abcba
    'aacabdkacaa'
]
for tc in tcs:
    print(Solution().longestPalindrome(tc))

# for inner in range(len(s)-1, outer-1, -1):
#                 if s[outer] != s[inner]:

#                     flag = False
#                     break
#             if flag and inner - outer > len(ret):
#                 ret = s[outer:inner]

    # def longestPalindromeWrong(self, s: str) -> str:
    #     ret = s[0]
    #     for left in range(len(s)):
    #         for right in range(len(s)-1, left-1, -1):
    #             print(f"({left}, {right})")
    #             flag = True
    #             mid = (left + right) // 2
    #             for st in range(left, mid):
    #                 print(
    #                     f"{left} ({st}~{right-st}) = ({s[st]}: {s[right-st]}) {right}")
    #                 if s[st] != s[right-st]:
    #                     flag = False
    #                     break
    #             if flag and right - left > len(ret):
    #                 print('updated: ', s[left:right+1])  # left = 1, right = 3
    #                 ret = s[left:right+1]
    #     return ret
