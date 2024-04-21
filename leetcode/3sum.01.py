from typing import List


class Solution:
    def threeSumV3(self, nums: List[int]) -> List[List[int]]:
        # 보통 sort 한 다음에 생각
        # nums = list(set(nums))
        nums_set = set(nums)
        nums.sort()
        l = len(nums)
        # print(nums)
        if nums[0] > 0:
            return []
        if nums[l-1] < 0:
            return []
        values = []
        zero_index_start = 0
        while nums[zero_index_start] < 0:
            zero_index_start += 1
        zero_index_end = zero_index_start
        while zero_index_end < l and nums[zero_index_end] == 0:
            zero_index_end += 1
        for i in range(zero_index_start-1):
            for j in range(i+1, zero_index_start):
                if (-(nums[i]+nums[j])) in nums_set:
                    values.append((nums[i], nums[j], -(nums[i]+nums[j])))
        if zero_index_start != zero_index_end:
            if zero_index_end - zero_index_start >= 3:
                values.append((0, 0, 0))
            for i in range(zero_index_start):
                for j in range(zero_index_end, l):
                    if nums[i]+nums[j] == 0:
                        values.append((nums[i], 0, nums[j]))
        for i in range(zero_index_end, l-1):
            for j in range(i+1, l):
                if (-(nums[i]+nums[j])) in nums_set:
                    values.append(((-(nums[i]+nums[j])), nums[i], nums[j]))
        # case1) zero_index 밑에서 2개, 위에서 1개
        # case2) zero_index 밑에서 1개, 포함, 위에서 1개
        # case3) zero_index 밑에서 1개, 위에서 2개

        return [list(value) for value in list(set(values))]

    def threeSumV1(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        l = len(nums)
        # print(nums)
        if nums[0] > 0:
            return []
        if nums[l-1] < 0:
            return []
        values = []
        for i in range(l):  # 3
            for j in range(i+1, l):
                for k in range(j+1, l):
                    selected = nums[i]+nums[j]+nums[k]

                    if selected == 0:
                        values.append((nums[i], nums[j], nums[k]))
        return [list(value) for value in list(set(values))]

    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # 보통 sort 한 다음에 생각
        # nums = list(set(nums))
        nums.sort()
        l = len(nums)
        # print(nums)
        if nums[0] > 0:
            return []
        if nums[l-1] < 0:
            return []
        values = []
        for i in range(l-2):  # 3
            if nums[i] > 0:
                break
            for j in range(i+1, l-1):
                half_way = nums[i]+nums[j]
                if half_way > 0:
                    break
                # elif half_way == 0 and nums[j+1] ==0:
#                   values.append((nums[i], nums[j], 0))
                for k in range(j+1, l):
                    selected = nums[i]+nums[j]+nums[k]
                    if selected > 0:
                        break
                    elif selected < 0:
                        continue
                    else:
                        values.append((nums[i], nums[j], nums[k]))
        return [list(value) for value in list(set(values))]


tcs = [
    [-1, 0, 1, 2, -1, -4, -2, -3, 3, 0, 4]

    # [-4, -1, -1, 0, 1, 2],
    # [-4, -1, 1, 2, 3, 4, 5],
    # [0, 1, 1],
    # [0, 0, 0],
    # [1, 1, 1],
    # [1, 1, -2]
]
for tc in tcs:
    ans = Solution().threeSum(tc)
    ans1 = Solution().threeSumV3(tc)
    print(ans)
    print(ans1)

    # group(i+1, sum)
    # - if k == 0: return sum == 0
    # if group(i+1, sum+nums[n])
    # if group(i, sum)
