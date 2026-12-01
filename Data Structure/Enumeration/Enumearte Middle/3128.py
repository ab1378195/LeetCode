from typing import List


class Solution:
    def numberOfRightTriangles(self, grid: List[List[int]]) -> int:
        col_sum = [sum(col) - 1 for col in zip(*grid)]
        ans = 0
        for row in grid:
            row_sum = sum(row) - 1
            ans += row_sum * sum(cs for num, cs in zip(row, col_sum) if num)
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.numberOfRightTriangles([[0, 1, 0], [0, 1, 1], [0, 1, 0]]))
    print(solution.numberOfRightTriangles([[1, 0, 0, 0], [0, 1, 0, 1], [1, 0, 0, 0]]))
    print(solution.numberOfRightTriangles([[1, 0, 1], [1, 0, 0], [1, 0, 0]]))
