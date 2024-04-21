class Solution:
    def isHappy(self, n: int) -> bool:
        visited = {}
        while n != 1:
            current = n
            new_n = 0
            while current != 0:
                digit = current % 10
                current = current // 10
                new_n += (digit * digit)
            if new_n == 1:
                return True
            if new_n in visited:
                return False
            visited[new_n] = 1
            n = new_n
        return True


tcs = [
    19,
    2,
    1,
    10
]
for tc in tcs:
    print(Solution().isHappy(tc))
