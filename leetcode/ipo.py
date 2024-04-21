from typing import List


class Solution:
    def binaryFind(self, numbers: List[int], threshold: int) -> int:
        if len(numbers) == 0:
            return -1
        start, end = 0, len(numbers) - 1
        max_value = float('-inf')
        while start <= end:
            mid = (start+end) // 2
            if numbers[mid] <= threshold:
                max_value = max(max_value, mid)
                start = mid + 1
            else:
                end = mid - 1
        return max_value if max_value != float('-inf') else -1

    def findMaximizedCapital(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        new_capital = [i for _, i in sorted(zip(profits, capital))]
        profits.sort()
        if k == 0:
            return w
        answer = w
        while k > 0:
            end = self.binaryFind(new_capital, answer)
            print(new_capital, answer, end)
            if end < 0:
                break
            else:
                # print(new_capital, end, answer)
                if new_capital[end] > answer:
                    break
                k -= 1
                answer += profits[end]
                profits = profits[:end] + profits[end+1:]
                new_capital = new_capital[:end] + new_capital[end+1:]
        return answer

    def findMaximizedCapitalV6(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        new_capital = [i for _, i in sorted(zip(profits, capital))]
        profits.sort()
        if k == 0:
            return w
        answer = w
        while k > 0:
            end = len(profits) - 1
            while end >= 0:
                if new_capital[end] > answer:
                    end -= 1
                else:
                    break
            if end < 0:
                break
            else:
                if new_capital[end] > answer:
                    break
                k -= 1
                answer += profits[end]
                profits = profits[:end] + profits[end+1:]
                new_capital = new_capital[:end] + new_capital[end+1:]
        return answer

    def findMaximizedCapitalV5(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        new_capital = [i for _, i in sorted(zip(profits, capital))]
        visited = [0 for i in range(len(profits))]
        profits.sort()
        if k == 0:
            return w
        answer = w
        while k > 0:
            print(visited)
            end = len(profits) - 1
            while end >= 0:
                if visited[end]:
                    end -= 1
                    continue
                if new_capital[end] > answer:
                    end -= 1
                else:
                    break
            if end < 0:
                break
            else:
                if visited[end]:
                    break
                visited[end] = 1
                k -= 1
                answer += profits[end]

        return answer

    def solve(self, k: int, w: int, profits: List[int], capital: List[int], previous_index: int) -> int:
        # print(k, w, profits, capital, previous_index)
        if k == 0:
            return w
        if len(profits) == 0:
            return w
        end = len(profits)-1
        while end >= 0:
            if capital[end] > w:
                end -= 1
            else:
                break
        if end < 0:
            return w

        mid = end
        new_capital = capital[:mid]+capital[mid+1:]
        new_profit = profits[:mid]+profits[mid+1:]
        ans = self.solve(k=k-1, w=w+profits[mid], profits=new_profit,
                         capital=new_capital, previous_index=mid)
        return ans

    def findMaximizedCapitalV4(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        new_capital = [i for _, i in sorted(zip(profits, capital))]
        profits.sort()
        return self.solveV4(k, w, profits=profits, capital=new_capital, previous_index=0)

    def solveV4(self, k: int, w: int, profits: List[int], capital: List[int], previous_index: int) -> int:
        # print(k, w, profits, capital, previous_index)
        if k == 0:
            return w
        if len(profits) == 0:
            return w

        # w 보다 작은 capitals 중에서 가장 profits이 큰 값을 찾는다.
        # 이미 profits이 정렬되어있으니까, 뒤에서부터 찾거나 / bs 로 찾으면 되지 않을까?
        # - bs의 start 는 이전 index+1, bs의 end 는 len
        # 그러면 bs 가 다음 선택지가 되니까, 그걸 선택하도록 유도하기.

        end = len(profits)-1
        # print('start=', start, 'end=', end)
        while end >= 0:
            if capital[end] > w:
                end -= 1
            else:
                break
        # end == 0 이거나 작아진 순간.
        if end < 0:
            return w
        # while end - start >= 0:
        #     mid = (start + end) // 2
        #     if capital[mid] > w:
        #         end = mid - 1
        #     else:
        #         start = mid + 1

        mid = end
        new_capital = capital[:mid]+capital[mid+1:]
        new_profit = profits[:mid]+profits[mid+1:]
        # print('mid=', mid, 'k=', k, 'end=', end, 'profits:', profits)
        ans = self.solveV4(k=k-1, w=w+profits[mid], profits=new_profit,
                           capital=new_capital, previous_index=mid)
        return ans

    def solveV3(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        answer = w
        if k == 0:
            return answer
        if len(profits) == 0:
            return answer
        n = len(profits) - 1
        while n >= 0:
            if capital[n] <= w:
                candidate = self.solve(
                    k=k-1,
                    w=w+profits[n],
                    profits=profits[:n]+profits[n+1:],
                    capital=capital[:n]+capital[n+1:],
                )
                answer = max(answer, candidate)
            break
            n -= 1
        return answer

    def findMaximizedCapitalV2(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        profits.sort()
        capital.sort()
        return self.solveV2(k=k, w=w, profits=profits, capital=capital, index=0)

    def solveV2(self, k: int, w: int, profits: List[int], capital: List[int], index: int) -> int:
        answer = w
        if k == 0:
            return answer
        if len(profits) == 0:
            return answer
        n = len(profits)
        for i in range(index, n):
            if capital[i] <= w:
                idx = i
                sliced_profits = profits[:i]+profits[i+1:]
                sliced_capital = capital[:i]+capital[i+1:]
                current = self.solve(
                    k=k-1, w=w+profits[idx], profits=sliced_profits, capital=sliced_capital, index=i)
                answer = max(answer, current)
        return answer

    def findMaximizedCapitalV1(self, k: int, w: int, profits: List[int], capital: List[int]) -> int:
        answer = w
        if k == 0:
            return answer
        if len(profits) == 0:
            return answer
        n = len(profits)
        for i in range(n):
            if capital[i] <= w:
                idx = i
                sliced_profits = profits[:i]+profits[i+1:]
                sliced_capital = capital[:i]+capital[i+1:]
                current = self.findMaximizedCapital(
                    k=k-1, w=w+profits[idx], profits=sliced_profits, capital=sliced_capital)
                answer = max(answer, current)
        return answer


tcs = [
    [2, 0, [1, 2, 3], [0, 1, 1]],  # 4
    [3, 0, [1, 2, 3], [0, 1, 2]],  # 6
    [10, 0, [1, 2, 3], [0, 1, 2]],  # 6
    [2, 0, [1, 2, 3], [0, 9, 10]],  # 1
]
for tc in tcs:
    ans = Solution().findMaximizedCapital(tc[0], tc[1], tc[2], tc[3])
    print(ans)
