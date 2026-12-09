class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        distance = [[0 for _ in range(len(word1)+1)]
                    for _ in range(len(word2)+1)]

        for i in range(1, len(word1)+1):
            distance[0][i] = i
        for i in range(1, len(word2)+1):
            distance[i][0] = i
        # print(distance)

        for i in range(1, len(word2)+1):
            for j in range(1, len(word1)+1):
                if word2[i-1] == word1[j-1]:
                    cost = 0
                else:
                    cost = 1
                distance[i][j] = min(
                    distance[i-1][j] + 1,
                    distance[i][j-1]+1,
                    distance[i-1][j-1]+cost
                )
        # print(distance)

        return distance[-1][-1]


tcs = [
    ["horse", "ros"],
    ["intention", "execution"]
]

for tc in tcs:
    print(Solution().minDistance(tc[0], tc[1]))
