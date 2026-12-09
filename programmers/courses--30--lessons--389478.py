def solution(n, w, num):
    # r, c
    # i = 1 ~ n 까지
    # r = (i // w)
    # c =
    # - r 가 0일 때, (i-1)
    # - r 가 1일 때, w - (i-w)
    # - r 가 2일 때, i-(w*r)-1
    # 몇 층의 몇까지
    # 내 위치 + 마지막 위치 => 위 몇층
    current_r = 0
    current_c = 0
    max_r = 0
    for i in range(n):
        r = i // w
        inner_i = i - (w*r)
        if r % 2 == 0:
            c = inner_i
        else:
            c = w - inner_i-1
        if i == num - 1:
            current_c = c
            current_r = r
        if c == current_c:
            max_r = r
        # print(f'({r},{c})', end=' ')
        # if (i+1) % w == 0:
        #     print()
    # answer = 0
    # print()
    return max_r - current_r + 1


# 19.36 - 19.54
tcs = [
    (22, 6, 8)
]
for tc in tcs:
    ans = solution(tc[0], tc[1], tc[2])
    print(ans)
