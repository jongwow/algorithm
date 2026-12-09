def solution(q1, q2):
    # q1 과 q2 의 합 / 2 를 구한다 = target

    # q1, q2 => 123

    p_sum = []
    p_sum.append(0)
    c = len(q1)+len(q2)
    for idx in range(1, c+1):
        if idx <= len(q1):
            p_sum.append(p_sum[idx-1]+q1[idx-1])
        else:
            t_idx = idx-len(q1)
            p_sum.append(p_sum[idx-1]+q2[t_idx-1])
    
    target_sum = p_sum[-1]//2
    
    idx_map = {}
    candidates = []
    for pi in range(len(p_sum)):
        ps = p_sum[pi]
        idx_map[ps] = pi
        if (target_sum - ps) in idx_map:
            candidates.append((pi, idx_map[target_sum-ps]))
    print(idx_map)
    print(candidates)
    print(p_sum[1] + p_sum[3])


tcs = [
    ([3, 2, 7, 2]	,[4, 6, 5, 1]	)
]

for tc in tcs:
    print(solution(tc[0], tc[1]))