from typing import List


# class Solution:
#     def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
#         if len(gas) == 1:
#             return 0
#         # costs 를 순회
#         # 가장 작은 값이 하나만 있다면 거기서 출발해서 도달하는지 확인
#         # 가장 작은 값이 2개 이상이라면 그 중 gas 가 높은 곳에서 출발

#         # idx 해서 현재 gas 보다 크면 return -1, 작으면 goon
#         min_idx = []
#         for idx in range(len(cost)):
#             if len(min_idx) == 0:
#                 min_idx.append(idx)
#                 continue
#             if cost[idx] < cost[min_idx[0]]:
#                 min_idx = [idx]
#             elif cost[idx] == cost[min_idx[0]]:
#                 min_idx.append(idx)

#         max_gas_idx = min_idx[0]
#         for idx in min_idx:
#             if gas[max_gas_idx] < gas[idx]:
#                 max_gas_idx = idx

#         idx = max_gas_idx
#         gas_sum = gas[idx]
#         while gas_sum >= cost[idx]:
#             gas_sum -= cost[idx]
#             idx += 1
#             if idx >= len(cost):
#                 idx = 0
#             gas_sum += gas[idx]
#             if idx == max_gas_idx:
#                 break
#         print('max_gas_idx:', max_gas_idx)
#         print('idx:', idx)
#         if idx == max_gas_idx:
#             return max_gas_idx
#         return -1
# class Solution:
#     def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
#         def solve(idx):
#             if gas[idx] < cost[idx]:
#                 return -1
#             start = idx
#             gas_sum = gas[idx]
#             while gas_sum >= cost[idx]:
#                 gas_sum -= cost[idx]
#                 idx += 1
#                 if idx >= len(cost):
#                     idx = 0
#                 if idx == start:
#                     return start
#                 gas_sum += gas[idx]
#             return -1

#         if len(gas) == 1:
#             if gas[0] < cost[0]:
#                 return -1
#             else:
#                 return 0
#         idx = 0
#         while idx < len(cost):
#             ret = solve(idx)
#             if ret != -1:
#                 return ret
#             idx += 1
#         return -1


class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        gas_sum = 0
        cost_sum = 0
        start = 0
        tank = 0

        for i in range(len(gas)):
            gas_sum += gas[i]
            cost_sum += cost[i]
            tank += gas[i] - cost[i]

            if tank < 0:
                start = i+1
                tank = 0
        if gas_sum < cost_sum:
            return -1
        return start


tcs = [
    # ([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]),
    # ([2, 3, 4], [3, 4, 3]),
    # ([5, 8, 2, 8], [6, 5, 6, 6]),
    # ([4], [5]),
    ([3, 1, 1], [1, 2, 2]),  # 0
    ([7, 1, 0, 11, 4], [5, 9, 1, 2, 5])  # 3
]

for tc in tcs:
    ans = Solution().canCompleteCircuit(tc[0], tc[1])
    print(ans)
