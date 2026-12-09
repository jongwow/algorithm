class Solution:

    def romanToIntV1(self, s: str) -> int:
        print(s)
        predefined = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000,
            'IV': 4,
            'IX': 9,
            'XL': 40,
            'XC': 90,
            'CD': 400,
            'CM': 900
        }
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return predefined[s[0]]
        if len(s) > 1:
            if s[:2] in predefined:
                return predefined[s[:2]] + self.romanToInt(s[2:])
            else:
                return predefined[s[:1]] + self.romanToInt(s[1:])

    def romanToInt(self, s: str) -> int:
        predefined = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000,
            'IV': 4,
            'IX': 9,
            'XL': 40,
            'XC': 90,
            'CD': 400,
            'CM': 900
        }
        i = 0
        n = 0
        while i < len(s):
            if i == len(s) - 1:
                n += predefined[s[i]]
                i += 1
            elif s[i:i+2] in predefined:
                n += predefined[s[i:i+2]]
                i += 2
            else:
                n += predefined[s[i]]
                i += 1
        return n


tcs = [
    "III",
    "LVIII",
    "MCMXCIV",
]

for tc in tcs:
    print(Solution().romanToInt(tc))
