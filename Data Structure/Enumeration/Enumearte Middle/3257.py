from typing import List
from math import inf


class Solution:
    def maximumValueSum(self, board: List[List[int]]) -> int:
        def update(row: List[int]) -> None:
            for j, x in enumerate(row):
                if x > p[0][0]:
                    if p[0][1] != j:
                        if p[1][1] != j:
                            p[2] = p[1]
                        p[1] = p[0]
                    p[0] = (x, j)
                elif x > p[1][0] and j != p[0][1]:
                    if p[1][1] != j:
                        p[2] = p[1]
                    p[1] = (x, j)
                elif x > p[2][0] and j != p[0][1] and j != p[1][1]:
                    p[2] = (x, j)

        m = len(board)
        suf = [None] * m
        # 记录每行的前三个最大值以及对应的所在列位置
        p = [(-inf, -1)] * 3
        for i in range(m - 1, -1, -1):
            update(board[i])
            suf[i] = p[:]

        ans = -inf
        # 后续p用来维护第一个车所在行的信息,即pre
        p = [(-inf, -1)] * 3
        for i, row in enumerate(board[:-2]):
            update(row)
            # 枚举中间的车
            for j2, y in enumerate(board[i + 1]):
                for x, j1 in p:
                    for z, j3 in suf[i + 2]:
                        if j1 != j2 and j1 != j3 and j2 != j3:
                            ans = max(ans, x + y + z)
                            # 每次都是先考虑行内的最大值,所以即使后续还有满足条件的也肯定比此时的小,不用再考虑该行了
                            break
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.maximumValueSum([[-3, 1, 1, 1], [-3, 1, -3, 1], [-3, 2, 1, 1]]))
    print(solution.maximumValueSum([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
    print(solution.maximumValueSum([[1, 1, 1], [1, 1, 1], [1, 1, 1]]))
