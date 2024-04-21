class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
        if right & left == 0:
            return 0
        left_most = 0
        while (left >> left_most) != 0:
            left_most += 1
        right_most = 0
        while (right >> right_most) != 0:
            right_most += 1
        # print(right_most, left_most)
        if right_most == left_most:
            return self.rangeBitwiseAnd3(left, right)
        return 0

    # def rangeBitwiseAnd2(self, left: int, right: int) -> int:
    #     left_most = left
    #     left_cnt = 0

    #     while left_most & (left_most + 1) != 0:
    #         left_cnt += 1
    #         left_most = left_most >> 1
    #     right_most = right
    #     right_cnt = 0

    #     while right_most & (right_most + 1) != 0:
    #         right_cnt += 1
    #         right_most = right_most >> 1
    #     print(left_most, right_most, left_cnt, right_cnt)
    #     most = max(left_cnt, right_cnt)
    #     return left_most << most

    def rangeBitwiseAnd3(self, left: int, right: int) -> int:
        left_shift = left
        right_shift = right
        cnt = 0

        while left_shift != right_shift:
            left_shift = left_shift >> 1
            right_shift = right_shift >> 1
            cnt += 1
        return left_shift << cnt

    def rangeBitwiseAndBF(self, left: int, right: int) -> int:
        s = left
        for st in range(left+1, right+1):
            s &= st
        return s

        # while left & (left + 1) != 0:


tcs = [
    [5, 7],  # 4
    [0, 0],  # 0
    [7, 15],  # 0
    #
    [1, 1],  # 1
    [5, 5],  # 5
    [3, 3],  # 3
    [4, 4],  # 4
    [1, 2147483647],  # 0
]
for tc in tcs:
    output = Solution().rangeBitwiseAnd(tc[0], tc[1])
    # expected = Solution().rangeBitwiseAndBF(tc[0], tc[1])

    print(output, end=' ')
    # if expected != output:
    #     print('Wrong!')
    # else:
    print()
    # 시작점의 bit 개수
    # 끝점의 bit 개수
    # - 1씩 더했을 때 몇개인지

    # 0 부터 7이라고 가정해보자.

    # 0 -> 0000
    # 1,   0001
    # 2 -> 0010
    # 3 -> 0011
    # 4 -> 0100
    # 5 -> 0101
    # 6 -> 0110
    # 7 -> 0111

    # 1의 자리 4번, 2의 자리 4번, 3의 자리 4번
    # n 이 2^k - 1 의 값이라면 (k=3)
    # 2^(k-1) = 2^2 = 4
    # 1의 자리는 4개, 2의 자리 4개, 3의 자리 4개.

    # 0 부터 3이라고 가정해보자.

    # 0 -> 0000
    # 1,   0001
    # 2 -> 0010
    # 3 -> 0011
    # n 이 2^k - 1 의 값이라면, (k = 2)
    # k비트로 만들 수 있는 상태는 2^k 개, 그 중 절반 => 2^(k-1)개
    # 1의 자리는 2개
