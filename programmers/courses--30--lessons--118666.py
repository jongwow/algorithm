def solution(survey, choices):
    def getIndex(ch):
        if ch == 'RT':
            return 0, 1
        if ch == 'TR':
            return 0, -1
        if ch == 'CF':
            return 1, 1
        if ch == 'FC':
            return 1, -1
        if ch == 'JM':
            return 2, 1
        if ch == 'MJ':
            return 2, -1
        if ch == 'AN':
            return 3, 1
        if ch == 'NA':
            return 3, -1
    indexes = [0, 0, 0, 0]
    for index in range(len(survey)):
        s = survey[index]
        v = choices[index]
        i, si = getIndex(s)
        indexes[i] += si*(v - 4)

    # 0130
    answer = ''
    if indexes[0] <= 0:
        answer += 'R'
    else:
        answer += 'T'
    if indexes[1] <= 0:
        answer += 'C'
    else:
        answer += 'F'
    if indexes[2] <= 0:
        answer += 'J'
    else:
        answer += 'M'
    if indexes[3] <= 0:
        answer += 'A'
    else:
        answer += 'N'

    print(indexes)
    # 0130
    return answer


tcs = [
    (["AN", "CF", "MJ", "RT", "NA"], [5, 3, 2, 7, 5])
]

for tc in tcs:
    print(solution(tc[0], tc[1]))
