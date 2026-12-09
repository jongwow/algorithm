from typing import List


class Solution:
    def hIndex(self, citations: List[int]) -> int:
        citations.sort()
        idx = len(citations)-1
        l = len(citations)
        h = 0
        while idx >= 0:
            if citations[idx] >= (l - idx):
                h = max(h, l - idx)
            idx -= 1
        return h


# [0,1,2,3,4]
# [0,1,3,5,6]
tcs = [
    [3, 0, 6, 1, 5],
    [1, 3, 1]
]
for tc in tcs:
    print(Solution().hIndex(tc))
