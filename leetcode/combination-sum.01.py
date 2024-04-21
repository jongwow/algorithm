from typing import List


class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        # candidate sort
        # 백트래킹?
        # - acc: 지금 덧셈중인 조합
        # - index: 현재 조회중인? (근데 어차피 중복가능해서 0부터)
        # - -
        answer = []

        # 부분문제.
        # idx 를 선택한 경우
        # idx 를 선택하지 않은 경우
        def solve(acc, acc_sum, idx):
            if target == acc_sum:
                answer.append(acc[:])
                return
            for i in range(idx, len(candidates)):
                if acc_sum+candidates[i] > target:
                    continue
                acc.append(candidates[i])
                solve(acc=acc, acc_sum=acc_sum+candidates[i], idx=i)
                acc.pop()
        solve([], 0, 0)
        return answer


tcs = [
    [[2, 3, 6, 7],  7],
    [[2, 3, 5], 8]
]
for tc in tcs:
    ans = Solution().combinationSum(tc[0], tc[1])
    print(ans)
