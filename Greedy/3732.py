class Solution:
    """最大乘积来源于当前两个数乘积中最小的负数或最大的正数,因此维护最小的两个负数和最大的两个正数.
    优化:实际上只用维护绝对值最大的两个数即可"""

    def maxProduct(self, nums: list[int]) -> int:
        if nums[0] > nums[1]:
            positives = [nums[0], nums[1]]
            negatives = [nums[1], nums[0]]
        else:
            positives = [nums[1], nums[0]]
            negatives = [nums[0], nums[1]]

        for num in nums[2:]:
            if num > 0:
                if num > positives[0]:
                    positives = [num, positives[0]]
                elif num > positives[1]:
                    positives = [positives[0], num]
            elif num < 0:
                if num < negatives[0]:
                    negatives = [num, negatives[0]]
                elif num < negatives[1]:
                    negatives = [negatives[0], num]

        return max(
            positives[0] * positives[1] * 100000,
            negatives[0] * negatives[1] * 100000,
            -positives[0] * negatives[0] * 100000,
        )


if __name__ == "__main__":
    solution = Solution()
    print(solution.maxProduct([-5, 7, 0]))
    print(solution.maxProduct([-4, -2, -1, -3]))
    print(solution.maxProduct([0, 10, 0]))
