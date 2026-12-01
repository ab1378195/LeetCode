from sortedcontainers import SortedList


class Solution:
    def find132pattern(self, nums: list[int]) -> bool:
        n = len(nums)
        if n < 3:
            return False
        pre = nums[0]
        suf = SortedList(nums[2:])
        for j in range(1, n - 1):
            if pre < nums[j]:
                index = suf.bisect_right(pre)
                if index < len(suf) and suf[index] < nums[j]:
                    return True
            pre = min(pre, nums[j])
            suf.remove(nums[j + 1])
        return False


if __name__ == "__main__":
    solution = Solution()
    print(solution.find132pattern([1, 2, 3, 4]))
    print(solution.find132pattern([3, 1, 4, 2]))
    print(solution.find132pattern([-1, 3, 2, 0]))
