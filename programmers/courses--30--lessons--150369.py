
# #include <stdio.h>
# #include <stdbool.h>
# #include <stdlib.h>

# // deliveries_len은 배열 deliveries의 길이입니다.
# // pickups_len은 배열 pickups의 길이입니다.
# long long solution(int cap, int n, int deliveries[], size_t deliveries_len, int pickups[], size_t pickups_len) {
#     long long answer = -1;
#     return answer;
# }
def solution(cap, n, deliveries, pickups):
    # 가장 먼 곳에 택배를 비우는 것
    # 만약 가장 먼곳 의 택배를 채우고도 남는다면, 가는 길에 떨구기
    # 만약 가장 먼곳 의 택배가 더 보내야한다면, ?
    # 오는 길에 greedy 하게 택배 수거하기
    # 만약 끝 단을 다 비웠다면, 하위 문제로 치환 가능
    upper_idx = n-1
    # upper 의 delivery 만큼 cap 채움
    # possible_cap = cap - upper.del
    # possible_cap = possible_cap + upper.del
    # upper.del = 0
    # possible_cap = possible_cap - upper.pick
    # upper.pick = 0
    # 만약 possible_cap 이 남으면 upper - 1 에 대해서도 동일하게 계산
    # 반복하다가 possible_cap = 0이 되면 그 때 나머지 것들 계산 완.
    # upper 를 바꿔줌.
    # while upper_idx > 0:
    #     inner_idx = upper_idx
    #     capa = cap
    #     while capa > 0:

    #         capa = capa - deliveries[inner_idx] # if capa > 0
    #         capa = capa + deliveries[inner_idx]
    #         capa = capa - pickups[inner_idx] # if capa > 0

    #         capa = capa - deliveries[inner_idx - 1]
    #         capa = capa + deliveries[inner_idx - 1]
    #         capa = capa - pickups[inner_idx - 1]
    result = 0
    while upper_idx > 0:
        print('upper_idx: ', upper_idx+1)
        result += (upper_idx+1)
        del_idx = upper_idx
        capa = cap
        # going up
        while (capa > 0 and del_idx >= 0):
            if capa <= deliveries[del_idx]:
                deliveries[del_idx] -= capa
                capa = 0
            else:
                capa -= deliveries[del_idx]
                deliveries[del_idx] = 0
                del_idx -= 1
        while del_idx >= 0:
            if deliveries[del_idx] == 0:
                del_idx -= 1
            else:
                break
        pic_idx = upper_idx
        # going down
        new_capa = 0
        while new_capa < cap and pic_idx >= 0:
            if pickups[pic_idx] - (cap - new_capa) > 0:
                pickups[pic_idx] -= (cap-new_capa)
                new_capa = cap
            else:
                new_capa += pickups[pic_idx]
                pickups[pic_idx] = 0
                pic_idx -= 1
        while pic_idx >= 0:
            if pickups[pic_idx] == 0:
                pic_idx -= 1
            else:
                break
        result += (upper_idx+1)
        upper_idx = max(pic_idx, del_idx)
        print(f"deliver idx: {del_idx + 1}, pickup idx: {pic_idx+1}")
        print(deliveries)
        print(pickups)
    return result


def solution(cap, n, deliveries, pickups):
    upper_idx = n-1
    result = 0
    while upper_idx >= 0:
        while upper_idx >= 0 and deliveries[upper_idx] == 0 and pickups[upper_idx] == 0:
            upper_idx -= 1
        if upper_idx < 0:
            break
        result += (upper_idx+1) * 2
        del_idx = upper_idx
        capa = cap
        # going up
        while (capa > 0 and del_idx >= 0):
            if capa <= deliveries[del_idx]:
                deliveries[del_idx] -= capa
                capa = 0
            else:
                capa -= deliveries[del_idx]
                deliveries[del_idx] = 0
                del_idx -= 1
        while del_idx >= 0:
            if deliveries[del_idx] == 0:
                del_idx -= 1
            else:
                break
        pic_idx = upper_idx
        # going down
        new_capa = 0
        while new_capa < cap and pic_idx >= 0:
            if pickups[pic_idx] - (cap - new_capa) > 0:
                pickups[pic_idx] -= (cap-new_capa)
                new_capa = cap
            else:
                new_capa += pickups[pic_idx]
                pickups[pic_idx] = 0
                pic_idx -= 1
        while pic_idx >= 0:
            if pickups[pic_idx] == 0:
                pic_idx -= 1
            else:
                break
    return result


def solution(cap, n, deliveries, pickups):
    answer = 0
    del_sum = 0
    pick_sum = 0

    for i in range(n-1, -1, -1):
        del_sum += deliveries[i]
        pick_sum += pickups[i]

        # 현재 집까지 필요한 총 배달/수거량이 0이면 스킵
        if del_sum == 0 and pick_sum == 0:
            continue

        # 현재 위치까지 cap으로 몇 번 와야 처리할 수 있는지 계산
        trips = 0
        while del_sum > 0 or pick_sum > 0:
            del_sum -= cap
            pick_sum -= cap
            trips += 1

        answer += (i + 1) * 2 * trips

    return answer


def solution(cap, n, deliveries, pickups):
    answer = 0
    d = deliveries[:]
    p = pickups[:]

    # 뒤에서부터 접근할 수 있도록
    while d or p:
        # 뒤에서 0인 값 제거
        while d and d[-1] == 0:
            d.pop()
        while p and p[-1] == 0:
            p.pop()
        if not d and not p:
            break

        distance = max(len(d), len(p))
        answer += distance * 2

        # 배달에서 cap만큼
        c = cap
        while d and c > 0:
            if d[-1] <= c:
                c -= d.pop()
            else:
                d[-1] -= c
                c = 0

        # 수거에서 cap만큼
        c = cap
        while p and c > 0:
            if p[-1] <= c:
                c -= p.pop()
            else:
                p[-1] -= c
                c = 0

    return answer


tcs = [
    (4, 5, [1, 0, 3, 1, 2], [0, 3, 0, 4, 0]),
    (2, 7, [1, 0, 2, 0, 1, 0, 2], [0, 2, 0, 1, 0, 2, 0]),
    (2, 2, [0, 0], [0, 4]),  # == 8
    (2, 2, [0, 4], [0, 0]),
]

for tc in tcs:
    print(solution(tc[0], tc[1], tc[2], tc[3]))
