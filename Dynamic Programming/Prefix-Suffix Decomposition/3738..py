class Solution:
    """枚举中间的替换元素,记suf[i+1]为以nums[i+1]开头的最长非递减子数组长度,pre[i-1]为以nums[i-1]结尾的最长非递减子数组长度.
    当nums[i+1]>=nums[i-1]时,nums[i]可替换为区间内的任意整数,得到长度为pre[i-1]+1+suf[i+1].
    否则可以把nums[i]拼在pre[i-1]后或suf[i+1]前,得到pre[i-1]+1和suf[i+1]+1,三种情况取最大值.
    pre可在遍历nums时顺便更新,从而只需维护一个int.
    """

    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1
        ans = 2
        suf = [0] * n
        suf[n - 1] = 1
        for i in range(n - 2, 0, -1):
            if nums[i] <= nums[i + 1]:
                suf[i] = suf[i + 1] + 1
                # 此处就可以直接考虑第三种情况:把nums[i]拼在suf[i+1]前,因此循环的i只用到1即可
                ans = max(ans, suf[i] + 1)
            else:
                suf[i] = 1

        pre = 1
        # 枚举中间的被替换数
        for i in range(1, n - 1):
            # 替换nums[i]
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, pre + 1 + suf[i + 1])
            if nums[i - 1] <= nums[i]:
                pre += 1
                ans = max(ans, pre + 1)  # 把nums[i]拼在pre[i-1]后
            else:
                pre = 1
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.longestSubarray([1, 2, 3, 1, 2]))
    print(solution.longestSubarray([2, 2, 2, 2, 2]))
