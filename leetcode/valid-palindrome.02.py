class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = ''
        for c in s:
            c_l = c.lower()
            if (ord(c_l) >= ord('a') and ord(c_l) <= ord('z')) or (ord(c_l) >= ord('0') and ord(c_l) <= ord('9')):
                new_s += c_l
        left = 0
        right = len(new_s)
        print(new_s)
        while left < right:
            if new_s[left] != new_s[right-1]:
                return False
            left += 1
            right -= 1
        return True


tcs = [
    # "A man, a plan, a canal: Panama",
    "0P",
]


for tc in tcs:
    print(Solution().isPalindrome(tc))
