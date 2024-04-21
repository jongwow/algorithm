class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        idx = 0
        bottom = 0
        length = 0
        ans = 0
        book = {}
        while idx < len(s):
            c = s[idx]
            if c in book:
                prev_idx = book[c]
                # start 부터 prev_idx 에 해당하는 것들은 제외하기
                while bottom <= prev_idx:
                    del book[s[bottom]]
                    bottom += 1
                    length -= 1
            book[c] = idx
            length += 1
            idx += 1
            if ans < length:
                ans = length
        # til 반복제외할때까지
        return ans


tcs = [
    "abcabcbb",
    "bbbbb",
    "pwwkew",
    "aab"
]

for tc in tcs:
    res = Solution().lengthOfLongestSubstring(tc)
    print(res)
