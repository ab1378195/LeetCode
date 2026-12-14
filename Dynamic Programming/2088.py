class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def solve(arr: list[list[int]]) -> int:
            # 定义dp[j+1]为顶点在(i,j)的倒金字塔的最大高度(行维度被优化掉了)
            dp = [0] * (len(arr[0]) + 2)
            ans = 0
            for row in arr:
                pre = 0  # 上一行的dp[j]
                for j, num in enumerate(row):
                    if num:
                        temp = dp[j + 1]
                        # 以(i+1,j+1)为顶点的倒金字塔最大高度是以(i,j),(i,j+1),(i,j+2)为顶点的三个倒金字塔最大高度中的最小值+1
                        dp[j + 1] = min(pre, dp[j + 1], dp[j + 2]) + 1
                        # 以(i,j)为顶点的倒金字塔可能的高度是h,h-1,...,2,因此对答案的贡献是h-1
                        ans += dp[j + 1] - 1
                        pre = temp
                    else:
                        pre = dp[j + 1]
                        dp[j + 1] = 0
            return ans

        return solve(grid) + solve(grid[::-1])


if __name__ == "__main__":
    solution = Solution()
    print(solution.countPyramids([[0, 1, 1, 0], [1, 1, 1, 1]]))
    print(solution.countPyramids([[1, 1, 1], [1, 1, 1]]))
    print(solution.countPyramids([[1, 0, 1], [0, 0, 0], [1, 0, 1]]))
    print(
        solution.countPyramids(
            [[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]]
        )
    )
