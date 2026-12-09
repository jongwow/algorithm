from typing import List
from heapq import *


class Solution:
    def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
        pq = []
        result = []
        for i in range(min(k, len(nums1))):
            heappush(pq, (nums1[i]+nums2[0], i, 0))

        while pq and len(result) < k:
            current_sum, i, j = heappop(pq)
            result.append([nums1[i], nums2[j]])

            if j + 1 < len(nums2):
                heappush(pq, (nums1[i]+nums2[j+1], i, j+1))
        return result[:k]

    # def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
    #     result = []
    #     priority_queue = []
    #     for n in nums1:
    #         heappush(priority_queue, [n + nums2[0], 0])
    #     while k > 0 and priority_queue:
    #         pair = heappop(priority_queue)
    #         sum, nums2_idex = pair[0], pair[1]
    #         result.append([sum - nums2[nums2_idex], nums2[nums2_idex]])
    #         if nums2_idex + 1 < len(nums2):
    #             heappush(priority_queue, [
    #                      sum - nums2[nums2_idex]+nums2[nums2_idex+1], nums2_idex])
    #         k -= 1
    #     return result
    # def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
    #     answer = []
    #     for n in nums1:
    #         for m in nums2:
    #             answer.append([n, m])
    #     answer.sort(key=lambda a: a[0]+a[1])
    #     return answer[:k]
    # def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
    #     if k == 0:
    #         return []
    #     elif len(nums1) == 1 and len(nums2) == 1:
    #         return [nums1[0], nums2[0]]
    #     else:
    #         left = 1
    #         right = 1
    #         answer = []
    #         used1 = [False for _ in range(nums1)]
    #         used2 = [False for _ in range(nums2)]
    #         used2[0] = used1[0] = True
    #         answer.append([nums1[0], nums2[0]])
    #         while left < len(nums1) and right < len(nums2):
    #             if len(answer) == k:
    #                 return answer
    #             if nums1[left] + nums2[right-1] < nums1[left-1] + nums2[right]:
    #                 answer.append([nums1[left], nums2[right-1]])
    #                 used2[right-1] = True
    #                 left += 1
    #             else:
    #                 answer.append([nums1[left-1], nums2[right]])
    #                 used1[left-1] = True
    #                 right += 1
    #         if left == len(nums1):
    #             while len(answer) != k and right < len(nums2):
    #                 answer.append([nums1[left-1], nums2[right]])
    #                 right += 1
    #         if right == len(nums2):
    #             while len(answer) != k and left < len(nums1):
    #                 answer.append([nums1[left], nums2[right-1]])
    #                 left += 1
    #         return answer
    # def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
    #     left = 1
    #     right = 1
    #     answer = []
    #     answer.append([nums1[0], nums2[0]])
    #     while left < len(nums1) and right < len(nums2):
    #         # print(left, right)
    #         # current = [nums1[left], nums2[right]]
    #         # current_sum = nums1[left] + nums2[right]
    #         # answer.append([nums1[left], nums2[right]])
    #         if len(answer) == k:
    #             return answer
    #         # 미래합의 왼쪽이 작으면 오른쪽 상승
    #         # 미래합의 오른쪽이 작으면 왼쪽 상승
    #         if nums1[left] + nums2[right-1] < nums1[left-1] + nums2[right]:
    #             answer.append([nums1[left], nums2[right-1]])
    #             left += 1
    #         else:
    #             answer.append([nums1[left-1], nums2[right]])
    #             right += 1
    #     print(left, right)
    #     # print(answer)
    #     if left == len(nums1):
    #         while len(answer) != k and right < len(nums2):
    #             answer.append([nums1[left-1], nums2[right]])
    #             right += 1
    #     if right == len(nums2):
    #         while len(answer) != k and left < len(nums1):
    #             answer.append([nums1[left], nums2[right-1]])
    #             left += 1
    #     print(left, right)
    #     return answer
    # def kSmallestPairs_wip(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
    #     left = 0
    #     right = 0
    #     answer = []
    #     answer.append([nums1[0], nums2[1]])
    #     while left < len(nums1) - 1 and right < len(nums2)-1:
    #         print(left, right)
    #         current = [nums1[left], nums2[right]]
    #         # current_sum = nums1[left] + nums2[right]
    #         answer.append(current)
    #         if len(answer) == k:
    #             return answer
    #         # 미래합의 왼쪽이 작으면 오른쪽 상승
    #         # 미래합의 오른쪽이 작으면 왼쪽 상승
    #         if nums1[left+1] + nums2[right] < nums1[left] + nums2[right+1]:
    #             left += 1
    #         else:
    #             right += 1
    #     # print(left, right)
    #     if left == len(nums1) - 1:
    #         while len(answer) == k:
    #             answer.append([nums1[left], nums2[right]])
    #             right += 1
    #     if right == len(nums2) - 1:
    #         while len(answer) == k:
    #             answer.append([nums1[left], nums2[right]])
    #             left += 1
    #     return answer
tcs = [
    # [[1, 7, 11], [2, 4, 6], 3],
    # [[1, 2], [3], 3],
    [[1, 1, 2], [1, 2, 3], 10]
]
for tc in tcs:
    a = Solution().kSmallestPairs(tc[0], tc[1], tc[2])
    print(a)
