from typing import List
from math import inf


class Solution:
    """最后一个数的计算时分母为0,该特殊处理放到循环外更好,循环内通过suf==0判断不一定代表是在处理最后一个数"""

    def minimumAverageDifference(self, nums: List[int]) -> int:
        suf = sum(nums)
        pre = 0
        ans = inf
        n = len(nums)
        ans_index = -1
        for i, num in enumerate(nums):
            suf -= num
            pre += num
            if suf == 0:
                res = pre // (i + 1)
            else:
                res = abs(pre // (i + 1) - suf // (n - i - 1))
            if res < ans:
                ans = res
                ans_index = i
        return ans_index


if __name__ == "__main__":
    solution = Solution()
    print(solution.minimumAverageDifference([2, 5, 3, 9, 5, 3]))
    print(solution.minimumAverageDifference([0]))
    print(solution.minimumAverageDifference([4, 2, 0]))
