from typing import List


class Solution:
    def permute1(self, nums: List[int]) -> List[List[int]]:
        # n 번째 인덱스를 선택한 경우, 안한 경우
        # - 다음 인덱스로 넘어감.
        # - 모두 비워질때까지 반복.
        answer = []
        visited = [0 for _ in nums]

        def solve(idx, acc, cnt):
            if cnt > 10:
                return
            print(idx, acc)
            if len(acc) == len(nums):
                answer.append(acc)
                return
            if idx == len(nums):
                solve(0, acc, cnt+1)
                return
            if visited[idx] == 0:
                solve(idx+1, acc, cnt+1)
                acc.append(nums[idx])
                visited[idx] = 1
                solve(idx+1, acc, cnt+1)
                visited[idx] = 0
            else:
                solve(idx+1, acc, cnt+1)
        solve(0, [], 1)
        return answer

    def permute_bruteforce(self, nums: List[int]) -> List[List[int]]:
        # n 번째 인덱스를 선택한 경우, 안한 경우
        # - 다음 인덱스로 넘어감.
        # - 모두 비워질때까지 반복.
        answer = []
        visited = [0 for _ in nums]
        for i in range(len(nums)):
            visited[i] = 1
            for j in range(len(nums)):
                if visited[j] == 1:
                    continue
                visited[j] = 1
                for k in range(len(nums)):
                    if visited[k] == 1:
                        continue
                    visited[k] = 1
                    answer.append([i, j, k])
                    visited[k] = 0
                visited[j] = 0
            visited[i] = 0
        return answer

    def permute(self, nums: List[int]) -> List[List[int]]:
        # n 번째 인덱스를 선택한 경우, 안한 경우
        # - 다음 인덱스로 넘어감.
        # - 모두 비워질때까지 반복.
        answer = []
        # visited = [0 for _ in nums]

        # def solve(nums, acc, visited):
        #     for i in range(len(nums)):
        #         if visited[i] == 1:
        #             continue
        #         visited[i] = 1
        #         acc.append(i)
        #         if len(acc) == len(nums):
        #             answer.append(acc)
        #             acc.pop()
        #         else:
        #     solve(nums, acc, visited)
        # visited[i] = 0
        visited = [0 for _ in nums]
        # 길이 한개 짜리의 순열
        # 길이 두개 짜리의 순열
        # 길이 두개 이상은 1개 +

        def solve(acc):
            if len(acc) == len(nums):
                answer.append(acc[:])
                return
            for i in range(len(nums)):
                if visited[i] == 1:
                    continue
                visited[i] = 1
                acc.append(nums[i])
                solve(acc)
                acc.pop()
                visited[i] = 0
        solve([])

        return answer


tcs = [
    [1, 2, 3]
]

for tc in tcs:
    print(Solution().permute(tc))
