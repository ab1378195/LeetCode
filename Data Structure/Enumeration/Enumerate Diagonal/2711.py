from typing import List
from collections import defaultdict


class Solution:
    """由于本题grid中数字的值域为[0,50],所以可以用位运算优化defaultdict.
    对于遇到的数字x,把二进制的第x位上变为1,最后统计该二进制数中1的数量即为不同数字的出现次数.
    """

    def differenceOfDistinctValues(self, grid: List[List[int]]) -> List[List[int]]:
        m = len(grid)
        n = len(grid[0])
        ans = [[0] * n for _ in range(m)]
        # 定义k=i-j+n,则[1,m+n-1]内的k可对应所有对角线
        for k in range(1, m + n):
            # 先统计右下角对角线
            bottom = defaultdict(int)
            # j=i+n-k
            for j in range(max(n - k, 0), min(m + n - k, n)):
                bottom[grid[k + j - n][j]] += 1
            top = defaultdict(int)
            for j in range(max(n - k, 0), min(m + n - k, n)):
                i = k + j - n
                if bottom[grid[i][j]] == 1:
                    del bottom[grid[i][j]]
                else:
                    bottom[grid[i][j]] -= 1
                ans[i][j] = abs(len(bottom.keys()) - len(top.keys()))
                top[grid[i][j]] += 1
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.differenceOfDistinctValues([[1, 2, 3], [3, 1, 5], [3, 2, 1]]))
    print(solution.differenceOfDistinctValues([[1]]))
