class Solution:
    # def isValid(self, s: str) -> bool:
    #     stack = []
    #     for c in s:
    #         if c == '(' or c == '[' or c == '{':
    #             stack.append(c)
    #         else:
    #             if len(stack) == 0:
    #                 return False
    #             h = stack.pop()
    #             if c == ')' and h == '(':
    #                 continue
    #             if c == ']' and h == '[':
    #                 continue
    #             if c == '}' and h == '{':
    #                 continue
    #             return False

    #     return len(stack) == 0
    def isMatching(self, left: str, right: str):
        pair = left+right
        if pair == '()' or pair == '[]' or pair == '{}':
            return True
        return False

    def isLeft(self, left: str):
        return left == '(' or left == '[' or left == '{'

    def isValid(self, s: str) -> bool:
        stack = []
        for c in s:
            if self.isLeft(c):
                stack.append(c)
            elif len(stack) == 0:
                return False
            else:
                left = stack.pop()
                if not self.isMatching(left, c):
                    return False
        return len(stack) == 0


tcs = [
    "()",
    "()[]{}",
    "(]",
    "([])",

]

for tc in tcs:
    print(Solution().isValid(tc))
