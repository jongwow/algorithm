from typing import List
from collections import deque


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        def binarySearch(arr, x):
            left, right = 0, len(arr) - 1
            while left <= right:
                mid = (left + right) // 2
                if arr[mid] < x:
                    left = mid + 1
                else:
                    right = mid - 1
            return left
        tails = []
        for n in nums:
            i = binarySearch(tails, n)
            if i == len(tails):
                tails.append(n)
            else:
                tails[i] = n
        return len(tails)

    def lengthOfLISDP(self, nums: List[int]) -> int:
        # A 는 (1) 원래 주어진 수열이거나, (2) 원래 주어진 수열의 원소 A[i] 에 대해 S[i+1, ...] 부분 수열에서 A[i] 큰 수들만 포함하는 부분 수열. (1), (2) 둘 중 하나
        # 부분 문제의 정의를 A[start]에서 시작하는 부분 증가 수열의 최대 길이 라 정의.
        cache = {}

        def solve(start):
            if (start+1) in cache:
                return cache
            ret = 1
            for next in range(start+1, len(nums)):
                if start == -1 or nums[start] < nums[next]:
                    ret = max(ret, solve(next) + 1)
            return ret

        return solve(-1) - 1

    def lengthOfLISBruteForce(self, nums: List[int]) -> int:
        def solve(A):

            if len(A) == 0:
                return 0
            ret = 0
            for i in range(len(A)):
                B = deque()
                for j in range(i+1, len(A)):
                    if A[i] < A[j]:
                        B.append(A[j])
                ret = max(ret, 1 + solve(B))
            return ret

        a = deque()
        for i in nums:
            a.append(i)
        return solve(a)

    def lengthOfLISV2(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        dp = [[0 for _ in range(len(nums))] for _ in range(len(nums))]

        def solve(bottom: int, idx: int, l: int):
            # print(bottom, idx, l)
            if idx == len(nums):
                # print('l:', l, 'bottom: ', bottom, ', idx: ', idx)
                return l
            # if dp[bottom][idx] != 0:
            #     return dp[bottom][idx]
            if nums[idx] <= nums[bottom]:
                dp[bottom][idx] = solve(bottom, idx+1, l)
                return dp[bottom][idx]
            dp[bottom][idx] = max(
                solve(idx, idx+1, l+1), solve(bottom, idx+1, l))
            return dp[bottom][idx]
        result = 0
        for i in range(len(nums)):
            result = max(result, solve(i, i+1, 1))
        return result

    def lengthOfLISV1(self, nums: List[int]) -> int:
        """
        dp[k] 는 0~k-1 까지의 값들 중 가장 length 가 긴 값.
        dp[k+1] 은 dp[k] 가 
        - 새로운 후보
        - 기존 강화
        0,1,2,2,3,4,5,6,0,8,9,7,9,10
        """
        if len(nums) == 0:
            return 0
        dp = {}

        def solve(acc: List[int], idx: int):
            if idx == len(nums):
                return len(acc)
            print(acc, idx)
            a = solve(acc[:], idx+1)
            t = a
            b = a
            if acc[-1] < nums[idx]:
                acc.append(nums[idx])
                t = nums[idx]
                b = solve(acc[:], idx+1)
            dp[idx] = [t, max(a, b)]
            return dp[idx][1]
        result = solve([-100000], 0)
        return result - 1


tcs = [
    [10, 9, 2, 5, 3, 7, 101, 18],
    [0, 1, 0, 3, 2, 3],
    [7, 7, 7, 7, 7, 7, 7],
    [3, 5, 6, 2, 5, 4, 19, 5, 6, 7, 12],  # 2, 4, 5, 6,7, 12
    [10, 9, 2, 5, 3, 7, 101, 18]



]

for tc in tcs:
    print(Solution().lengthOfLIS(tc))
