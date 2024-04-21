from typing import List


class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        checked = [False for _ in range(n)]
        answer = []

        def combi(idx):
            if n == idx:
                ans = []
                cnt = 0
                for i in range(n):
                    if checked[i] == 1:
                        ans.append(i+1)
                        cnt += 1
                if cnt == k:
                    answer.append(ans)
                return
            checked[idx] = False
            combi(idx+1)
            checked[idx] = True
            combi(idx+1)
        combi(0)
        return answer
        # {i 가 포함되고 k-1 개 선택} U {i 가 포함되지 않고 k 개 선택}
        # elem 을 제외한다.


tcs = [
    [4, 2],
    [2, 2],
    [3, 1],
    [1, 1],
    [3, 3],
]
for tc in tcs:
    print(Solution().combine(tc[0], tc[1]))
