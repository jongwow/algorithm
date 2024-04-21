from typing import List


def binarySearch(numbers: List[int], target: int) -> int:
    # 만약 없다면 len(numbers) 반환
    start = 0
    end = len(numbers)
    while start < end:
        p = (start + end) // 2
        if numbers[p] == target:
            return p
        if numbers[p] < target:
            start = p+1
        else:
            end = p
    pass


def binarySearch2(numbers: List[int], target: int) -> int:
    start = 0
    end = len(numbers) - 1
    while end - start >= 0:
        mid = (start+end)//2
        if numbers[mid] == target:
            return mid
        elif numbers[mid] > target:
            end = mid - 1
        else:
            start = mid + 1
    return -1

# 주어진 numbers 중에서 threshold보다 크거나 같은 값중 제일 작은 값을 찾기


def binaryFindThresholdMin(numbers: List[int], threshold: int) -> int:
    if len(numbers) == 0:
        return -1
    start, end = 0, len(numbers) - 1
    min_value = float('inf')
    while start <= end:
        mid = (start+end) // 2
        if numbers[mid] >= threshold:
            min_value = min(min_value, mid)
            end = mid - 1
        else:
            start = mid + 1
    return min_value if min_value != float('inf') else -1


def binaryFindThresholdMax(numbers, threshold):
    if len(numbers) == 0:
        return -1
    start, end = 0, len(numbers) - 1
    max_value = float('-inf')
    while start <= end:
        mid = (start+end) // 2
        if numbers[mid] <= threshold:
            max_value = max(max_value, mid)
            start = mid + 1
        else:
            end = mid - 1
    return max_value if max_value != float('-inf') else -1


given = [1, 3, 5, 7, 8, 9]
given = [2]
given = [0, 1, 2]

# 1, 3, 3, 5, 5, 7
# 0, 1, 1, 2, 2, 3
targets = [
    # 1, 2, 3, 4, 5, 6
    0
]
for target in targets:
    output = binaryFindThresholdMax(given, target)
    print(output)
expected = 1
