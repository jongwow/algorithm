from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Space=O(n), Time=O(n)
        n = len(nums)
        prefix = [0] * n
        suffix = [0] * n
        prefix[0] = nums[0]
        suffix[n-1] = nums[n-1]
        for idx in range(1, n):
            prefix[idx] = prefix[idx-1] * nums[idx]
            suffix[n - 1 - idx] = suffix[n - 1 - idx+1] * nums[n - idx - 1]
        answers = [0 for _ in range(n)]
        answers[0] = suffix[1]
        answers[n-1] = prefix[n - 1 - 1]
        for idx in range(1, n-1):
            answers[idx] = prefix[idx-1] * suffix[idx+1]
        return answers

    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Space=O(1), 하지만 Time=O(n ^ 2)
        n = len(nums)
        answer = [0] * n

        for i in range(n):
            ret = 1
            for j in range(n):
                if j == i:
                    continue
                ret *= nums[j]
            answer[i] = ret
        return answer


tcs = [
    [1, 2, 3, 4],
    [-1, 1, 0, -3, 3],
]

for tc in tcs:
    print(Solution().productExceptSelf(tc))
