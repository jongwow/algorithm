class Solution1:
    def isPalindrome(self, x: int) -> bool:
        x_str = str(x)
        i = 0
        while i < (len(x_str) / 2):
            if x_str[i] != x_str[len(x_str)-i-1]:
                return False
            i += 1
        return True


class Solution2:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        divs = []
        while x:
            divs.append(x % 10)
            x = x // 10
        idx = 0
        while idx < (len(divs) / 2):
            if divs[idx] != divs[len(divs)-idx-1]:
                return False
            idx += 1
        return True


class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x != 0 and x % 10 == 0):
            return False
        y = 0
        while x > y:
            y = y * 10 + x % 10
            x = x // 10
        return x == y or (x == y // 10)


print(Solution().isPalindrome(121))
