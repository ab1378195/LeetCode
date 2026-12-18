from itertools import accumulate
from math import inf


class Solution:
    """定义s_num[i+1]为nums[0]到nums[i]的元素和,s_cost[i+1]为cost[0]到cost[i]的前缀和,
    则损失函数可变形为s_num[r+1]*(s_cost[r+1]-s_cost[l])+k*i*(s_cost[r+1]-s_cost[l]).
    假如原数组被分为了三段A,B,C,则损失分别为A,2B,3C.可以重整后变为A+B+C,B+C,C,虽然每段损失有变化但整体是不变的.
    从而损失能写为s_num[r+1]*(s_cost[r+1]-s_cost[l])+k*(s_cost[n]-s_cost[l]).
    定义dp[i+1]表示下标[0,i]分割后的最小总代价,枚举最后一个子数组左端点j,有递推关系式:
    dp[i+1]=min dp[j] + s_num[i+1]*(s_cost[i+1]-s_cost[j]) + k*(s_cost[n]-s_cost[j]),
    i和j分别相当于子数组的r和l.
    通过斜率(凸包)优化可以把当前的O(n^2)进一步优化为O(n).
    """

    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        s_cost = list(accumulate(cost, initial=0))
        dp = [inf] * (n + 1)
        dp[0] = 0
        # 注意该for循环的startIndex=1,相当于使用的是i+1
        for i, s_num in enumerate(accumulate(nums), 1):
            for j in range(i):
                dp[i] = min(
                    dp[i],
                    dp[j]
                    + s_num * (s_cost[i] - s_cost[j])
                    + k * (s_cost[n] - s_cost[j]),
                )
        return dp[n]


if __name__ == "__main__":
    solution = Solution()
    print(solution.minimumCost([3, 1, 4], [4, 6, 6], 1))
    print(
        solution.minimumCost(
            [4, 8, 5, 1, 14, 2, 2, 12, 1], [7, 2, 8, 4, 2, 2, 1, 1, 2], 7
        )
    )
