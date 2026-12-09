class Solution:
    # def minWindow(self, s: str, t: str) -> str:
    #     tMap = {}
    #     unique_m = 0
    #     for c in t:
    #         if c in tMap:
    #             tMap[c] += 1
    #         tMap[c] = 1

    #     start = 0
    #     end = 0
    #     length = len(s)
    #     m = len(t)
    #     while length >= len(t):
    #         print('start=', start, ', end=', end)
    #         while end < len(s):
    #             if s[end] in tMap and tMap[s[end]] > 0:
    #                 tMap[s[end]] -= 1
    #                 m -= 1
    #             # check
    #             if m == 0:
    #                 break
    #             end += 1
    #         length = max(length, end-start)
    #         while start < end:
    #             if s[start] in tMap:
    #                 if tMap[s[start]] < 0:
    #                     start += 1
    #                     continue  # 계속 줄여
    #                 else:
    #                     break  # 그만 줄여
    #             else:
    #                 start += 1

    #         length = max(length, end-start)
    #     return length
    def minWindow(self, s: str, t: str) -> str:
        tMap = {}
        for c in t:
            if c in tMap:
                tMap[c] += 1
            else:
                tMap[c] = 1

        start = 0
        end = 0
        m = len(t)
        length = float('inf')
        min_start = 0
        min_end = 0
        while end < len(s):
            while m > 0 and end < len(s):
                if s[end] in tMap:
                    tMap[s[end]] -= 1
                    if tMap[s[end]] >= 0:
                        m -= 1
                end += 1
            while m == 0:
                if end - start < length:
                    min_end = end
                    min_start = start
                    length = min_end-min_start
                if s[start] in tMap:
                    tMap[s[start]] += 1
                    if tMap[s[start]] > 0:
                        m += 1
                start += 1

        return "" if length == float('inf') else s[min_start:min_end]


tcs = [
    ['ADOBECODEBANC', 'ABC'],
    ['a', 'a'],
    ['a', 'aa'],
    ['aa', 'aa'],

]
# ADOBECODEBANC

for tc in tcs:
    ans = Solution().minWindow(tc[0], tc[1])
    print(ans)
