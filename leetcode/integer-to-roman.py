class Solution:
    def intToRomanV1(self, num: int) -> str:

        ans = ""
        # 1000 의 자리
        while num // 1000 >= 1:
            num -= 1000
            ans += "M"
        print(num, ans)
        while num / 100 >= 1:
            h = num // 100
            if h == 9:
                num -= 900
                ans += "CM"
            elif h == 4:
                num -= 400
                ans += "CD"
            elif h >= 5:
                h -= 5
                num -= 500
                ans += "D"
            else:
                h -= 1
                num -= 100
                ans += "C"
        print(num, ans)
        while num // 10 >= 1:
            h = num // 10
            print(h)
            if h == 9:
                num -= 90
                ans += "XC"
            elif h == 4:
                num -= 40
                ans += "XL"
            elif h >= 5:
                num -= 50
                ans += "L"
            else:
                num -= 10
                ans += "X"
        print(num, ans)
        while num > 0:
            h = num
            if h == 9:
                num -= 9
                ans += "IX"
            elif h == 4:
                num -= 4
                ans += "IV"
            elif h >= 5:
                num -= 5
                ans += "V"
            else:
                num -= 1
                ans += "I"

        return ans

    def intToRoman(self, num: int) -> str:
        # 로마 숫자와 대응하는 값을 리스트로 정렬
        value_map = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I")
        ]

        ans = ""

        for value, symbol in value_map:
            while num >= value:
                num -= value
                ans += symbol

        return ans


tcs = [
    # 3749,
    58
]
for tc in tcs:
    ans = Solution().intToRoman(tc)
    print(ans)
