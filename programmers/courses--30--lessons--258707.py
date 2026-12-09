# https://school.programmers.co.kr/learn/courses/30/lessons/258707


# 1540

# def solution(coin, cards):
#     answer = 0
#     n = len(cards)
#     holdings = cards[0:n//3]
#     cards = cards[n//3:]
#     print(cards)
#     roundNum = 0
#     while True:
#         roundNum+=1
#         # base case
#         if len(cards) == 0:
#             return answer

#         candidates = cards[0:2]
#         candidates
#         cards = cards[2:]

#         combinations = [] # [(a,b)] where sum(a,b) = 13
#         for i in range(len(holdings)-1):
#             for j in range(i, len(holdings)):
#                 if sum(holdings[i], holdings[j]) == n+1:
#                     combinations.append((i, j))


#         # base case

#     print(holdings)

#     return answer
# def solution(coin, cards):
#     answer = 0
#     # 현재 갖고 있는 카드와 미래에 가질 카드들의 조합이 13인 것들
#     # coin 은 그 경우에 도달하기 위한 cost?
#     # (6,7)
#     # 1 은 미래의 12를 위해 =>
#     # 10 은 현재의 3을 위해
#     # cards 는 중복이 없음. 즉, 현재 선택한 값에 매핑되는 값은 단 하나! 그 단 하나가 현재 holdings / deck / X 의 차이.
#     # 만약 current_card 가 holdings 에 있다면 무조건 구매하는게 이득
#     # 만약 current_card 가 deck 에 있다면 계산해야함
#     # - coin을 소모해서 언젠가 도달할 수 있다. => 구매
#     # - coin을 소모해서 언젠가 도달할 수 없다. => 노구매
#     # 만약 current_card 가 없다면 무조건 버림

#     # "coin을 소모해서 도달 여부" => 브루트포스 (백트래킹으로 계산)
#     # - 선택했을 때
#     # - 선택하지 않았을 때

#     # --- pre ---#
#     n = len(cards)
#     cardMap = {}
#     for card in cards:
#         cardMap[card] = True
#     cardInfo = {}
#     for card in cards:
#         opp = n+1 - card  # 홀/짝 -> 홀. 유니크
#         if opp in cardMap:
#             cardInfo[opp] = True
#             cardInfo[card] = True

#     cardIndex = 0
#     holdings = cards[0:n//3]
#     cardIndex = n//3

#     queues = []  # (현재 holdings / coin)
#     queues.append((holdings[:], coin, cardIndex))
#     _max = cardIndex
#     while len(queues) != 0:
#         current_hold, current_coin, current_index = queues.pop()
#         _max = max(_max, current_index)
#         two_cards = cards[current_index:current_index+2]
#         cnt = 0
#         if (not (n+1-two_cards[0]) in cardInfo) or (current_coin == 0):
#             pass
#         else:
#             opp = n+1-two_cards[0]
#             if opp in current_hold:
#                 next_hold = current_hold[:]
#                 next_hold.remove(opp)
#                 queues.append((next_hold, current_coin-1, current_index+2))

#         if (not (n+1-two_cards[1]) in cardInfo) or (current_coin == 0):
#             pass
#         else:
#             opp = n+1-two_cards[1]
#             current_hold.append(two_cards[1])
#             cnt += 1
#             queues.append((current_hold, current_coin-1, current_index+2))
#             current_hold.pop()
#         if cnt == 2:
#             current_hold.append(two_cards[0])
#             current_hold.append(two_cards[1])
#             queues.append((current_hold, current_coin-1, current_index+2))

#         # current_hold 에서 한 쌍을 찾아서 제거

#         # can proceed to next round?
# return answer

def solution(coin, cards):
    n = len(cards)
    holdings = cards[:n//3]
    deck_index = n//3
    cache = {}

    def remove_pairs(holds):
        new_states = []
        for i in range(len(holds)):
            for j in range(i+1, len(holds)):
                if holds[i] + holds[j] == n + 1:
                    new_state = holds[:i] + holds[i+1:j] + holds[j+1:]
                    new_states.append(new_state)
        return new_states

    def remove_pairs_2(holds):
        new_states = []
        found = False
        l = len(holds)
        for i in range(l):
            for j in range(i+1, l):
                if holds[i] + holds[j] == n + 1:
                    found = True
                    # i, j 인덱스의 카드를 제거한 새로운 상태 생성
                    new_state = holds[:i] + holds[i+1:j] + holds[j+1:]
                    new_states.append(new_state)
        if not found:
            # 더 제거할 쌍이 없으면 현재 상태 그대로 반환
            return [holds]
        else:
            result = []
            # 각 제거 후 상태에 대해 재귀적으로 remove_pairs 호출
            for state in new_states:
                result.extend(remove_pairs_2(state))
            return result

    def dfs(holds, left_coin, current_index, rounds):
        state = (tuple(sorted(holds)), left_coin, current_index)
        if state in cache:
            return cache[state]

        if current_index >= n:
            return rounds + 1

        card1 = cards[current_index]
        card2 = cards[current_index+1]

        max_rounds = rounds
        select_cards1 = []
        if left_coin > 0:
            new_holds = holds[:] + [card1]
            select_cards1.append((new_holds, left_coin-1))
        select_cards1.append((holds[:], left_coin))

        # 첫 번째 카드 결정에 따른 두 번째 카드 결정 분기
        for h_after_card1, coin_after_card1 in select_cards1:
            decisions_card2 = []
            if coin_after_card1 > 0:
                new_holdings = h_after_card1[:] + [card2]
                decisions_card2.append((new_holdings, coin_after_card1 - 1))
            decisions_card2.append((h_after_card1[:], coin_after_card1))

            for new_holdings, coin_after_card2 in decisions_card2:
                # 현재 holdings 상태에서 쌍 제거를 시도합니다.
                possible_holdings_states = remove_pairs_2(new_holdings)
                if not possible_holdings_states:
                    # 유효한 쌍을 제거할 수 없다면, 해당 분기는 종료됩니다.
                    max_rounds = max(max_rounds, rounds)
                else:
                    for state_holdings in possible_holdings_states:
                        # 다음 라운드로 진행: current_index 2 증가, 라운드 카운트 증가
                        max_rounds = max(
                            max_rounds,
                            dfs(state_holdings, coin_after_card2,
                                current_index + 2, rounds + 1)
                        )

        cache[state] = max_rounds
        return max_rounds
    return dfs(holdings, coin, deck_index, 0)


def solution(coin, cards):
    n = len(cards)
    # 처음에 n/3 장의 카드를 손에 들고 시작
    initial_hand = cards[:n // 3]
    deck_idx = n // 3  # 다음에 뽑을 카드의 인덱스
    memo = {}

    def remove_pair(hand):
        """
        hand에서 두 카드의 합이 n+1인 쌍을 제거한 후,
        (쌍 한 개만 제거하는) 새로운 손 상태들을 모두 반환합니다.
        """
        new_hands = []
        L = len(hand)
        for i in range(L):
            for j in range(i + 1, L):
                if hand[i] + hand[j] == n + 1:
                    # i, j번 카드를 제거한 새 hand
                    new_hand = [hand[k] for k in range(L) if k != i and k != j]
                    new_hands.append(new_hand)
        return new_hands

    def dfs(hand, coin_left, deck_idx, rounds):
        # 상태를 (정렬된 hand, coin_left, deck_idx)로 정의하여 중복 계산을 피함
        state = (tuple(sorted(hand)), coin_left, deck_idx)
        if state in memo:
            return memo[state]
        # 카드 뭉치에 더 이상 2장이 없으면, 현재 라운드를 시도한 것으로 간주
        if deck_idx >= n:
            return rounds + 1

        max_rounds = rounds  # 지금까지 도달한 최대 라운드 (최소 rounds)

        # 이번 라운드에 카드 2장을 드로우
        card1 = cards[deck_idx]
        card2 = cards[deck_idx + 1]

        # 두 카드 각각에 대해 구매(True) 혹은 버림(False) 선택지를 모두 고려
        for buy1 in [True, False]:
            if buy1 and coin_left > 0:
                new_hand1 = hand[:] + [card1]
                coin1 = coin_left - 1
            else:
                new_hand1 = hand[:]
                coin1 = coin_left
            for buy2 in [True, False]:
                if buy2 and coin1 > 0:
                    new_hand2 = new_hand1[:] + [card2]
                    coin2 = coin1 - 1
                else:
                    new_hand2 = new_hand1[:]
                    coin2 = coin1

                # 이제 new_hand2 상태에서 반드시 한 쌍(합이 n+1인)을 내야 라운드를 클리어할 수 있음.
                new_hands = remove_pair(new_hand2)
                if not new_hands:
                    # 만약 쌍 제거가 불가능하다면,
                    # 이번 라운드를 시도했으므로 rounds+1을 반환 (즉, 라운드가 도달한 것으로 간주)
                    max_rounds = max(max_rounds, rounds + 1)
                else:
                    for hand_after_removal in new_hands:
                        result = dfs(hand_after_removal, coin2,
                                     deck_idx + 2, rounds + 1)
                        max_rounds = max(max_rounds, result)
        memo[state] = max_rounds
        return max_rounds

    return dfs(initial_hand, coin, deck_idx, 0)


def solution(coin, cards):
    n = len(cards)
    m = n // 2  # 전체 쌍의 개수 (n은 6의 배수이므로 n/2는 정수)

    # 각 카드의 등장 위치(0-indexed)를 미리 계산 (cards는 1~n가 모두 등장)
    pos = [0] * (n + 1)
    for i, c in enumerate(cards):
        pos[c] = i

    # 각 카드의 가용 시점을 계산하는 함수
    def avail(x):
        # 카드 x가 초기 손에 있다면
        if pos[x] < n // 3:
            return 0
        # 덱에서 등장한 경우:
        # round = floor((i - n/3)/2) + 1
        return ((pos[x] - n // 3) // 2) + 1

    # 각 쌍 (x, n+1-x) (x=1..n/2)에 대해 (ready, cost)를 계산
    pairs = []
    for x in range(1, n//2 + 1):
        y = n + 1 - x
        a_x = avail(x)
        a_y = avail(y)
        rdy = max(a_x, a_y)
        # cost: 0 if 카드가 초기 손, 1 if 덱에서 구매해야 함.
        cst = (0 if a_x == 0 else 1) + (0 if a_y == 0 else 1)
        pairs.append((rdy, cst))

    # 정렬: 먼저 ready 오름차순, 그 후 cost 오름차순
    pairs.sort(key=lambda t: (t[0], t[1]))

    # dp[j] = 최소 동전 소비로 j개의 쌍(즉, j라운드의 제출 쌍)을 완성할 수 있을 때의 비용
    # 쌍을 선택할 때, 선택된 쌍들을 오름차순 정렬했을 때, i번째 쌍은 반드시 ready <= i (1-indexed)를 만족해야 함.
    INF = 10**10
    dp = [INF] * (m + 1)
    dp[0] = 0  # 0쌍 완성: 비용 0

    # pairs를 순회하면서, 쌍 하나씩 선택하는 경우를 고려합니다.
    # 순서대로 처리하면 선택된 쌍은 이미 ready 값 오름차순을 만족하게 됩니다.
    for (rdy, cst) in pairs:
        # 뒤에서부터 업데이트: j -> j+1
        for j in range(m - 1, -1, -1):
            if dp[j] != INF:
                # j+1번째 쌍으로 추가하려면, 이 쌍의 ready 값이 j+1 (1-indexed) 이하여야 함.
                if rdy <= j + 1:
                    dp[j + 1] = min(dp[j + 1], dp[j] + cst)

    # coin_budget 내에서 최대 몇 쌍을 완성할 수 있는지 찾습니다.
    max_pairs = 0
    for j in range(m + 1):
        if dp[j] <= coin:
            max_pairs = j

    # 게임 규칙에 따라, 마지막 라운드는 카드 뭉치 소진 시점에도 포함되므로,
    # 게임에서 도달 가능한 최대 라운드 수 = (완성한 쌍의 개수) + 1
    return max_pairs + 1


tcs = [
    (4, [3, 6, 7, 2, 1, 10, 5, 9, 8, 12, 11, 4]),  # 5,
    (3, [1, 2, 3, 4, 5, 8, 6, 7, 9, 10, 11, 12]),  # 2
    (2, [5, 8, 1, 2, 9, 4, 12, 11, 3, 10, 6, 7]),  # 4
    (10, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18])  # 1,

]

for tc in tcs:
    ans = solution(tc[0], tc[1])
    print(ans)
