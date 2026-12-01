from typing import List


class Solution:
    def maximumTripletValue(self, nums: List[int]) -> int:
        n = len(nums)
        suf = [0] * n
        suf[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suf[i] = max(suf[i + 1], nums[i])
        pre = 0
        ans = 0
        for i in range(n - 1):
            ans = max(ans, (pre - nums[i]) * suf[i + 1])
            pre = max(pre, nums[i])
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.maximumTripletValue([12, 6, 1, 2, 7]))
    print(solution.maximumTripletValue([1, 10, 3, 4, 19]))
    print(solution.maximumTripletValue([1, 2, 3]))
