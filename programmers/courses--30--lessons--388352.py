def solution(n, q, ans):
    candidates = []

    def backtrack(remain, combination, next):
        if remain == 0:
            candidates.append(combination[:])
        else:
            for i in range(next, n+1):
                combination.append(i)
                backtrack(remain-1, combination, i+1)
                combination.pop()
    backtrack(5, [], 1)

    def check(candidate, tried, matched):
        cnt = 0
        for v in candidate:
            for c in tried:
                if v == c:
                    cnt += 1
        return cnt == matched

    answer = 0
    for candidate in candidates:
        flag = True
        for i in range(len(q)):
            if not check(candidate, q[i], ans[i]):
                # print('i=', i, ', candidate=', candidate,
                #       ', q[i]=', q[i], ', ans[i]=', ans[i])
                flag = False
                break
        if flag:
            answer += 1
    return answer


# def solution(n, q, ans):
#     # i번째 시도 -> 정답 개수로 조합 계산 (아마 많겠지?)
#     answer = 0
#     return answer


tcs = [
    (10, [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [3, 7, 8, 9, 10],
     [2, 5, 7, 9, 10], [3, 4, 5, 6, 7]], [2, 3, 4, 3, 3]),
    (15, [[2, 3, 9, 12, 13], [1, 4, 6, 7, 9], [1, 2, 8, 10, 12],
     [6, 7, 11, 13, 15], [1, 4, 10, 11, 14]], [2, 1, 3, 0, 1])
]
for tc in tcs:
    ans = solution(tc[0], tc[1], tc[2])

    print(ans)

# 16:44 시작
# 17:05 stopped
# 17:24 started
# 17:33 end
