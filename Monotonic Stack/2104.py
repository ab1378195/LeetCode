from math import inf


class Solution:
    """单调栈解法:求解每个值作为最大值/最小值出现在哪些子数组中,并做了多少贡献.
    以最大值为例,对于元素nums[i],若严格大于其的左侧元素在left[i],严格大于其的右侧元素在right[i],
    那么若nums[i]能作为最大值出现在子数组中,左端点可选范围是[left[i]+1,i],右端点可选范围为[i,right[i]-1].
    因此对应子数组的数目为(i-left[i])*(right[i]-i),贡献即为(i-left[i])*(right[i]-i)*nums[i].
    """

    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0
        stack = [-1]  # 哨兵(用于表示最左侧的边界就是首个元素)
        # 最大值贡献(添加一个inf确保栈内所有数均被弹出)
        for r, num in enumerate(nums + [inf]):
            # 该while循环保证存在栈内索引对应的元素非递增
            while len(stack) > 1 and num > nums[stack[-1]]:
                i = stack.pop()  # 求解nums[i]贡献
                # 在弹出了i后,栈顶就是i左侧第一个严格大于nums[i]的位置
                ans += (i - stack[-1]) * (r - i) * nums[i]
            stack.append(r)

        stack = [-1]
        # 最小值贡献
        for r, num in enumerate(nums + [-inf]):
            while len(stack) > 1 and num < nums[stack[-1]]:
                i = stack.pop()
                ans -= (i - stack[-1]) * (r - i) * nums[i]
            stack.append(r)

        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.subArrayRanges([1, 2, 3]))
    print(solution.subArrayRanges([1, 3, 3]))
    print(solution.subArrayRanges([4, -2, -3, 4, 1]))
