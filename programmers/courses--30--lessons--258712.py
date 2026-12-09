# 2309
# 2318
# 2341
# 2401


def solution(friends, gifts):
    mat_presents_count = [
        [0 for _ in range(len(friends))] for _ in range(len(friends))]
    mat_presents_index = [[0 for _ in range(3)] for _ in range(len(friends))]
    GIVE_INDEX = 0
    RECEIVED_INDEX = 1
    FUTURE_INDEX = 2  # 역시 자네야~

    # pre-
    friend_index = {}
    index = 0
    for friend in friends:
        friend_index[friend] = index
        index += 1

    # main
    for gift in gifts:
        _from, _to = gift.split()
        mat_presents_count[friend_index[_from]][friend_index[_to]] += 1
        mat_presents_index[friend_index[_from]][GIVE_INDEX] += 1
        mat_presents_index[friend_index[_to]][RECEIVED_INDEX] += 1
        mat_presents_index[friend_index[_from]][FUTURE_INDEX] = mat_presents_index[friend_index[_from]
                                                                                   ][GIVE_INDEX] - mat_presents_index[friend_index[_from]][RECEIVED_INDEX]
        mat_presents_index[friend_index[_to]][FUTURE_INDEX] = mat_presents_index[friend_index[_to]
                                                                                 ][GIVE_INDEX] - mat_presents_index[friend_index[_to]][RECEIVED_INDEX]

    print(mat_presents_count)
    print(mat_presents_index)
    # calculate result
    result = 0
    for outer in range(len(friends)):
        outer_count = 0
        for inner in range(len(friends)):
            flag = False
            if outer == inner:
                # continue
                flag = False
            if mat_presents_count[outer][inner] > mat_presents_count[inner][outer]:
                outer_count += 1
                flag = True
            elif mat_presents_count[outer][inner] == mat_presents_count[inner][outer]:
                if mat_presents_index[outer][FUTURE_INDEX] > mat_presents_index[inner][FUTURE_INDEX]:
                    outer_count += 1
                    flag = True
            else:
                flag = False
                # continue
            print(friends[outer], friends[inner], flag)
        result = max(result, outer_count)

    return result


tcs = [
    (["muzi", "ryan", "frodo", "neo"], ["muzi frodo", "muzi frodo", "ryan muzi",
     "ryan muzi", "ryan muzi", "frodo muzi", "frodo ryan", "neo muzi"]),
    (["joy", "brad", "alessandro", "conan", "david"], ["alessandro brad",
     "alessandro joy", "alessandro conan", "david alessandro", "alessandro david"]),
    (["a", "b", "c"], ["a b", "b a", "c a", "a c", "a c", "c a"])
]
for tc in tcs:
    ans = solution(tc[0], tc[1])
    print(ans)
