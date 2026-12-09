def solution(schedules, timelogs, startday):
    answer = 0
    for i in range(len(schedules)):  # len(schedules) == 직원 수
        candidate = True
        for j in range(7):
            if (startday + j) % 7 == 6:  # SAT
                continue
            if (startday + j) % 7 == 0:  # SUN
                continue
            bound = schedules[i] + 10
            if bound % 100 >= 60:
                bound += 100
                bound -= 60
            if bound < timelogs[i][j]:
                candidate = False
                break
        if candidate:
            answer += 1
    # 12분정도 걸림
    return answer


tcs = [
    ([700, 800, 1100], [[710, 2359, 1050, 700, 650, 631, 659], [800, 801,
     805, 800, 759, 810, 809], [1105, 1001, 1002, 600, 1059, 1001, 1100]], 5),
    ([730, 855, 700, 720], [[710, 700, 650, 735, 700, 931, 912], [908, 901, 805, 815, 800,
     831, 835], [705, 701, 702, 705, 710, 710, 711], [707, 731, 859, 913, 934, 931, 905]], 1)
]

for tc in tcs:
    ans = solution(tc[0], tc[1], tc[2])
    print(ans)
