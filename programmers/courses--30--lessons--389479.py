from collections import deque

#  1958 - 2015


def solution(players, m, k):

    q = deque()
    current_server = 0
    inc_count = 0
    for turn in range(len(players)):
        player = players[turn]
        if len(q) > 0 and q[0][0] == turn:
            a, b = q.popleft()
            current_server -= b
        if (current_server + 1) * m <= player:
            next_server = player // m
            delta = next_server - current_server
            q.append((turn + k, delta))
            current_server += delta
            inc_count += delta
    return inc_count


tcs = [
    ([0, 2, 3, 3, 1, 2, 0, 0, 0, 0, 4, 2, 0, 6, 0, 4, 2, 13, 3, 5, 10, 0, 1, 5], 3, 5),

]

for tc in tcs:
    print(solution(tc[0], tc[1], tc[2]))
