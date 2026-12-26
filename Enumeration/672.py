class Solution:
    """四种按钮的周期为1,2,2,3,因此最小公共周期为6,即灯泡1和灯泡7的状态总是一致的,所以只需考虑min(6,n)的灯泡状态即可.
    对于一个按钮,按偶数次是没有变化的,所以只考虑按了奇数次的按钮.
    设有k个按钮按了奇数次,则k需满足k<=presses且(presses-k) mod 2==0,即presses和k奇偶性相同.
    4个按钮总共有16种组合情况,考虑所有这些组合情况中有几个是符合题意的k并求解状态即可.
    """

    def flipLights(self, n: int, presses: int) -> int:
        # 通过mask校对按钮的作用范围,避免n<6时引入了不存在的灯泡
        mask = (1 << min(6, n)) - 1
        flips = (0b111111 & mask, 0b101010 & mask, 0b010101 & mask, 0b001001 & mask)

        st = set()  # 去重
        for i in range(1 << len(flips)):
            k = i.bit_count()
            if k <= presses and (presses - k) % 2 == 0:
                state = 0
                for j, flip in enumerate(flips):
                    if i >> j & 1:  # 开关j按了奇数次
                        state ^= flip
                st.add(state)
        return len(st)


if __name__ == "__main__":
    solution = Solution()
    print(solution.flipLights(1, 1))
    print(solution.flipLights(2, 1))
    print(solution.flipLights(3, 1))
