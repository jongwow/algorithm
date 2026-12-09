def printSquare(aa):
    for r in aa:
        print(r)
    print()


# class Solution:
#     def convert(self, s: str, numRows: int) -> str:
#         def cal_columns():
#             l = len(s)
#             ret = 0
#             if l <= numRows:
#                 return 1
#             if numRows == 1:
#                 return l
#             ret += (l // (2 * numRows - 2)) * (numRows - 1)
#             left = l % (2 * numRows - 2)
#             if left <= numRows:
#                 ret += 1
#             else:
#                 ret += 1
#                 left -= numRows
#                 ret += left
#             return ret
#         if numRows == 1:
#             return s
#         col = cal_columns()
#         square = [['' for _ in range(col)] for _ in range(numRows)]
#         lefts = s[:]
#         down = True
#         targetY = 0
#         targetX = 0
#         idx = 0
#         while idx < len(lefts):
#             c = lefts[idx]
#             idx += 1
#             square[targetY][targetX] = c
#             printSquare(square)
#             if down:
#                 if targetY == numRows - 1:
#                     down = False
#                     targetY -= 1
#                     targetX += 1
#                 else:
#                     targetY += 1
#             else:
#                 if targetY == 0:
#                     down = True
#                     targetY += 1
#                 else:
#                     targetY -= 1
#                     targetX += 1

#         def stringify(sq):
#             ret = ''
#             for r in sq:
#                 ret += ''.join(r)
#             return ret
#         ret = stringify(square)
#         return ret
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        def cal_location(ss):
            l = len(ss)
            col = 0
            col += (l // (2 * numRows - 2))  # * (numRows - 1)
            row = l % (2 * numRows - 2)
            if row <= numRows-1:
                return (col, row)
            else:
                if row == numRows:
                    row -= numRows
                col += row
                return (col, numRows-row)

        for i in range(len(s)):
            a = cal_location(s[:i+1])
            print(s[:i+1], a)

        return s


tcs = [
    ["PAYPALISHIRING", 3],  # PAHNAPLSIIGYIR
    # ["PAYPALISHIRING", 4],  # PINALSIGYAHRPI
    # ["A", 1],
    # ["AB", 1]
    # ["ABC", 1]
]

for tc in tcs:
    ans = Solution().convert(tc[0], tc[1])
    print(ans)
