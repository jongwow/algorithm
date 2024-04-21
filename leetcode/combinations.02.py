from typing import List


class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        answer = []

        def backtrack(remain, combi, next):
            if remain == 0:
                answer.append(combi[:])
            else:
                for i in range(next, n+1):
                    combi.append(i)
                    backtrack(remain-1, combi, i+1)
                    combi.pop()
        backtrack(k, [], 1)
        return answer


tcs = [
    [4, 2],
    [2, 2],
    [3, 1],
    [1, 1],
    [3, 3],
]
for tc in tcs:
    print(Solution().combine(tc[0], tc[1]))
