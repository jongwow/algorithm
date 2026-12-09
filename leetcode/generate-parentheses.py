from typing import List


class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []

        def dfs(left, right, s):
            if len(s) == n * 2:
                result.append(s)
                return
            if left < n:
                dfs(left+1, right, s+'(')
            if right < left:
                dfs(left, right+1, s+')')
            return

        dfs(0, 0, '')
        return result

    def generateParenthesisV1(self, n: int) -> List[str]:
        def dfs(left, right, s):
            if len(s) == n * 2:
                res.append(s)
                return

            if left < n:
                dfs(left + 1, right, s + '(')

            if right < left:
                dfs(left, right + 1, s + ')')

        res = []
        dfs(0, 0, '')
        return res

    def generateParenthesisWrong2(self, n: int) -> List[str]:
        answers = []
        """
        1개
        ()
        2개
        (solve(1))
        ()solve(1)
        solve(1)()
        3개
        (solve(2))
        solve(2)()
        ()solve(2)
        
        4개
        3()
        ()3
        (3)
        (2)(2)
        # (1)(1)(1)

        5개
        4()
        ()4

        (1)(1)(1)(1)
        (2)(2)(2)
        (3)(3)
        (4)

        n개
        n-1 ()
        () n-1
        (n-1)
        (n-2)(n-2)
        ...
        (1)(1)...(1)
        """

        ##
        def solve(m, d):
            if m == 0:
                answers.append(d[:])
                return
            solve(m-1, "()"+d)
            solve(m-1, d+"()")
            for i in range(m):
                candidate = ""
                for _ in range(i, m):
                    candidate += "("+d+")"
                solve(i, candidate)
        solve(n, "")
        return list(set(answers))
    # def generateParenthesisWrong(self, n: int) -> List[str]:
    #     answers = []

    #     def backTrack(nn, ancestor):
    #         if nn == 0:
    #             answers.append(ancestor[:])
    #             return

    #         backTrack(nn-1, "(" + ancestor + ")")
    #         backTrack(nn-1, "()" + ancestor)
    #         backTrack(nn-1, ancestor + "()")

    #     backTrack(n, "")
    #     return list(set(answers))


tcs = [
    3,
    # 1,
]

for tc in tcs:
    print(Solution().generateParenthesis(tc))
