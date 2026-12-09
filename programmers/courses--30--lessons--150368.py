def solution(users, emoticons):
    emoticons.sort()
    discounts = [10, 20, 30, 40]

    combis = []

    def combination(depth, acc):
        if depth == len(emoticons):
            combis.append(acc[:])
            return
        for dist in discounts:
            acc.append(dist)
            combination(depth+1, acc)
            acc.pop()
    combination(0, [])

    print(combis)

    answer_0 = 0
    answer_1 = 0
    for emojis in combis:
        print(emojis)
        _plus = 0
        _sum = 0
        for uid in range(len(users)):
            user = users[uid]
            user_sum = 0
            for emo_id in range(len(emoticons)):
                if user[0] <= emojis[emo_id]:
                    discount = ((100 - emojis[emo_id]) / 100)
                    user_sum += int(discount * emoticons[emo_id])
            if user_sum >= user[1]:
                _plus += 1
                print(f"user({uid}): 플러스유저, {user[1]} <= {user_sum}")
            else:
                print(f"user({uid}): 개별구입, {user[1]} > {user_sum}")
                _sum += user_sum
        if answer_0 < _plus:
            answer_0 = _plus
            answer_1 = _sum
        if answer_0 == _plus:
            answer_1 = max(answer_1, _sum)
        print()
    return [answer_0, answer_1]


def solution(users, emoticons):
    emoticons.sort()
    discounts = [10, 20, 30, 40]
    combis = []

    def combination(depth, acc):
        if depth == len(emoticons):
            combis.append(acc[:])
            return
        for dist in discounts:
            acc.append(dist)
            combination(depth+1, acc)
            acc.pop()
    combination(0, [])
    answer_0 = 0
    answer_1 = 0
    for emojis in combis:
        _plus = 0
        _sum = 0
        for uid in range(len(users)):
            user = users[uid]
            user_sum = 0
            flag = True
            for emo_id in range(len(emoticons)):
                if user[0] <= emojis[emo_id]:
                    discount = ((100 - emojis[emo_id]))
                    user_sum += int((discount * emoticons[emo_id]) // 100)
                if user_sum >= user[1]:
                    print(f"user({uid}): 플러스유저, {user[1]} <= {user_sum}")
                    _plus += 1
                    flag = False
                    break
            if flag:
                print(f"user({uid}): 개별구입, {user[1]} > {user_sum}")
                _sum += user_sum
        if answer_0 < _plus:
            answer_0 = _plus
            answer_1 = _sum
        elif answer_0 == _plus:
            answer_1 = max(answer_1, _sum)
        else:
            continue
    return [answer_0, answer_1]


tcs = [
    ([[40, 10000], [25, 10000]], [7000, 9000]),
    ([[10, 100]], [10, 10, 10, 10, 5000])
]

for tc in tcs:
    print(solution(tc[0], tc[1]))
