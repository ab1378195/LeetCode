from typing import List


class Solution:
    def sortMatrix(self, grid: List[List[int]]) -> List[List[int]]:
        n = len(grid)
        # 设k=i-j+n,枚举k即枚举从右上往左下的对角线
        for k in range(1, 2 * n):
            # 确定j即可唯一确定i,因此确定每个对角线的j范围
            min_j = max(n - k, 0)
            max_j = min(2 * n - 1 - k, n - 1)
            arr = [grid[k + j - n][j] for j in range(min_j, max_j + 1)]
            # 若j的最小值可到0说明在处理下半区的对角线
            arr.sort(reverse=min_j == 0)
            for j, val in zip(range(min_j, max_j + 1), arr):
                grid[k + j - n][j] = val
        return grid


if __name__ == "__main__":
    solution = Solution()
    print(solution.sortMatrix([[1, 7, 3], [9, 8, 2], [4, 5, 6]]))
    print(solution.sortMatrix([[0, 1], [1, 2]]))
    print(solution.sortMatrix([[1]]))
