class Solution:
    """考虑前后缀分解,pre和suf分别维护前面和后面的等差数列,枚举中间的被替换整数.
    设d=(nums[i+1]-nums[i-1])/2,d必须为整数,若nums[i-1]-nums[i-2]=d=nums[i+2]-nums[i+1],则考虑pre和suf拼接为pre[i-1]+1+suf[i+1].
    若只满足d=nums[i-1]-nums[i-2],则仅拼接pre和nums[i],nums[i+1]为pre[i-1]+2,同理有suf[i+1]+2.
    还可考虑被替换整数直接放在pre后或suf前分别得到pre[i-1]+1和suf[i+1]+1"""

    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)  # 题目声明了n>=4,不用额外特判
        ans = 0
        # suf[i]是以nums[i]开头的最长等差数列长度
        suf = [0] * n
        suf[n - 1] = 1
        suf[n - 2] = 2
        # 注意该循环维护suf考虑被替换数放在suf前实际上也是考虑了把被替换数放在pre后的情况,两者只是公差为相反数.
        # 但是,为了能同时考虑两种对称情况,i必须要遍历到0,因为suf[0]虽然无意义,但反过来的pre可能是有意义的.
        # 也正因为此,当数组本就为等差数列时,suf[0]会存储错误信息导致计算出比数组长度大1的值需要修正.
        for i in range(n - 3, -1, -1):
            if nums[i] + nums[i + 2] == nums[i + 1] * 2:
                suf[i] = suf[i + 1] + 1
            else:
                suf[i] = 2
            # 考虑把被替换数放在suf前
            ans = max(ans, suf[i] + 1)
        ans = min(ans, n)

        # pre是以nums[i-1]结尾的最长等差数列长度
        pre = 1
        for i in range(1, n - 1):
            diff = nums[i + 1] - nums[i - 1]
            # 必须为整数才能替换
            if diff % 2 == 0:
                diff //= 2
                equal_left = i > 1 and diff == nums[i - 1] - nums[i - 2]
                equal_right = i + 2 < n and diff == nums[i + 2] - nums[i + 1]
                if equal_left and equal_right:
                    ans = max(ans, pre + 1 + suf[i + 1])
                elif equal_left:
                    ans = max(ans, pre + 2)
                elif equal_right:
                    ans = max(ans, suf[i + 1] + 2)

            if i > 1 and nums[i] + nums[i - 2] == nums[i - 1] * 2:
                pre += 1
            else:
                pre = 2
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.longestArithmetic([9, 7, 5, 10, 1]))
    print(solution.longestArithmetic([1, 2, 6, 7]))
