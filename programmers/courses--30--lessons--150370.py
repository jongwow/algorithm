# 0039
# 0100
def solution(today, terms, privacies):
    DAYS = 28
    MONTH = 12

    def parse_date_str(given):
        # given: yyyy.mm.dd
        given_year, given_month, given_day = list(map(int, given.split(".")))
        return [given_year, given_month, given_day]

    def add_month(given, duration):
        days = duration * DAYS
        given_year, given_month, given_day = given

        given_day += days

        overflow_month = (given_day - 1) // DAYS
        given_month += overflow_month
        given_day = given_day - DAYS * overflow_month

        overflow_year = (given_month - 1) // MONTH
        given_year += overflow_year
        given_month = given_month - MONTH * overflow_year
        return [given_year, given_month, given_day]

    def is_before(a, b):
        return a < b

    answer = []
    today_p = parse_date_str(today)

    terms_map = {}
    for t in terms:
        category, duration = t.split(' ')
        terms_map[category] = duration  # add_month()
    for idx in range(len(privacies)):
        p = privacies[idx]
        start_date, category = p.split(' ')
        expire_date_p = add_month(parse_date_str(
            start_date), int(terms_map[category]))
        if not is_before(today_p, expire_date_p):
            answer.append(idx+1)
    return answer


tcs = [
    ("2022.05.19", ["A 6", "B 12", "C 3"], [
     "2021.05.02 A", "2021.07.01 B", "2022.02.19 C", "2022.02.20 C"]),
    ("2020.01.01", ["Z 3", "D 5"], ["2019.01.01 D", "2019.11.15 Z",
     "2019.08.02 D", "2019.07.01 D", "2018.12.28 Z"])
]
for tc in tcs:
    print(solution(tc[0], tc[1], tc[2]))
