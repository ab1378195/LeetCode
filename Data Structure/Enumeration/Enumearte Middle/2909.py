from typing import List
from math import inf


class Solution:
    def minimumSum(self, nums: List[int]) -> int:
        n = len(nums)
        suf = [0] * n
        suf[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suf[i] = min(suf[i + 1], nums[i])
        ans = inf

        pre = nums[0]
        for i in range(1, n - 1):
            if pre < nums[i] > suf[i + 1]:
                ans = min(ans, pre + nums[i] + suf[i + 1])
            pre = min(pre, nums[i])
        return -1 if ans == inf else ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.minimumSum([8, 6, 1, 5, 3]))
    print(solution.minimumSum([5, 4, 8, 7, 10, 2]))
    print(solution.minimumSum([6, 5, 4, 3, 4, 5]))
