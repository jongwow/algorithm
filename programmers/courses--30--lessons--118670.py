# 2026 - 2049

from collections import deque

# sol1: BruteForce


def solution(rc, operations):
    def shiftRow(arr):
        tmp = arr[-1]
        for i in range(len(arr)-1, 0, -1):
            arr[i] = arr[i-1][:]
        arr[0] = tmp[:]
        return arr

    def rotate(arr):
        # top
        top = arr[0][0]
        for i in range(len(arr)-1):
            arr[i][0] = arr[i+1][0]
        for i in range(len(arr[0])-1):
            arr[len(arr)-1][i] = arr[len(arr)-1][i+1]
        for i in range(len(arr)-1):
            arr[len(arr)-1-i][len(arr[0]) -
                              1] = arr[len(arr)-1-i-1][len(arr[0])-1]
        for i in range(len(arr[0])-1):
            arr[0][len(arr[0])-1-i] = arr[0][len(arr[0])-1-i-1]
        arr[0][1] = top
        return arr
    answer = rc
    for op in operations:
        if op == 'ShiftRow':
            shiftRow(answer)
        else:
            rotate(answer)
    return answer


def solution(rc, operations):
    answer = [[0 for _ in range(len(rc[0]))] for _ in range(len(rc))]

    def calculate(r, c):
        next_r = r
        next_c = c
        for op in operations:
            if op == 'Rotate':
                if next_r == 0 and next_c < len(rc[0]) - 1:
                    next_c += 1
                elif next_r == 0 and next_c == len(rc[0])-1:
                    next_r += 1
                elif next_c == len(rc[0])-1 and next_r < len(rc)-1:
                    next_r += 1
                elif next_c == len(rc[0])-1 and next_r == len(rc)-1:
                    next_c -= 1
                elif next_r == len(rc)-1 and next_c > 0:
                    next_c -= 1
                elif next_r == len(rc)-1 and next_c == 0:
                    next_r -= 1
                elif next_c == 0 and next_r > 0:
                    next_r -= 1
                elif next_c == 0 and next_r == 0:
                    next_c += 1
                else:
                    continue
            if op == 'ShiftRow':
                next_r += 1
                if next_r % len(rc) == 0:
                    next_r = 0
        return next_r, next_c
    for r in range(len(rc)):
        for c in range(len(rc[0])):
            next_r, next_c = calculate(r, c)
            answer[next_r][next_c] = rc[r][c]
    return answer


def solution(rc, operations):
    from collections import deque

    n, m = len(rc), len(rc[0])

    # 테두리와 중앙을 나누어 저장
    rows = deque()
    left = deque()
    right = deque()
    center = deque()

    for row in rc:
        left.append(row[0])
        right.append(row[-1])
        center.append(deque(row[1:-1]))

    for op in operations:
        if op == "ShiftRow":
            left.rotate(1)
            right.rotate(1)
            center.rotate(1)

        elif op == "Rotate":
            # 테두리를 회전
            # 상단
            center[0].appendleft(left.popleft())
            right.appendleft(center[0].pop())
            # 우측
            center[-1].append(right.pop())
            left.append(center[-1].popleft())

    # 재조합
    result = []
    for l, c, r in zip(left, center, right):
        result.append([l] + list(c) + [r])
    return result


tcs = [
    ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], ["Rotate", "ShiftRow"])
]

for tc in tcs:
    ans = solution(tc[0], tc[1])
    print(ans)

    # top = arr[0][0]
    # arr[0][0] = arr[1][0]
    # arr[1][0] = arr[2][0]
    # arr[2][0] = arr[2][1]
    # arr[2][1] = arr[2][2]
    # arr[2][2] = arr[1][2]
    # arr[1][2] = arr[0][2]
    # arr[0][2] = arr[0][1]
    # arr[0][1] = top
