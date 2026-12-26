class Solution:
    """灯泡数量较大如1e9时,位运算方案不可行.可用Counter统计,再排序返回偶数项即可."""

    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        # 用一个二进制数来表示100个灯泡的状态,第i位为1代表第i个灯泡开启,0代表灯泡关闭
        states = 0
        for bulb in bulbs:
            states ^= 1 << bulb

        ans = []
        for i in range(1, 101):
            states >>= 1
            if states & 1:
                ans.append(i)
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.toggleLightBulbs([10, 30, 20, 10]))
    print(solution.toggleLightBulbs([100, 100]))
