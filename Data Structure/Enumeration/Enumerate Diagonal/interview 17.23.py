from typing import List
from sortedcontainers import SortedList


class Solution:
    def findSquare(self, matrix: List[List[int]]) -> List[int]:
        n = len(matrix)
        # 记录每个格子左右上下方向最近的1的位置
        left1 = [[0] * n for _ in range(n)]
        right1 = [[0] * n for _ in range(n)]
        up1 = [[0] * n for _ in range(n)]
        down1 = [[0] * n for _ in range(n)]

        for i, row in enumerate(matrix):
            l = -1
            for j, x in enumerate(row):
                if x:
                    l = j
                left1[i][j] = l

            r = n
            for j in range(n - 1, -1, -1):
                if row[j]:
                    r = j
                right1[i][j] = r

        for j, col in enumerate(zip(*matrix)):
            u = -1
            for i, x in enumerate(col):
                if x:
                    u = i
                up1[i][j] = u

            d = n
            for i in range(n - 1, -1, -1):
                if col[i]:
                    d = i
                down1[i][j] = d

        ans = (0, 0, 0)
        for k in range(n * 2 - 1):
            sl = SortedList()
            min_j = max(k - n + 1, 0)
            max_j = min(k, n - 1)
            # 记录每个右上角顶点最多能服务到的位置,从而在未来将其移除
            to_remove = [[] for _ in range(n)]

            for j in range(max_j, min_j - 1, -1):
                i = k - j
                if matrix[i][j] == 0:
                    # 考虑(i,j)作为右上角
                    sl.add(i)
                    sz = min(j - left1[i][j], down1[i][j] - i)
                    to_remove[i + sz - 1].append(i)

                    # 考虑(i,j)作为左下角
                    sz = min(right1[i][j] - j, i - up1[i][j])
                    i2 = sl[sl.bisect_right(i - sz)]
                    ans = max(ans, (i - i2 + 1, -i2, -j))

                for i2 in to_remove[i]:
                    sl.discard(i2)
        return [-ans[1], -ans[2], ans[0]] if ans[0] else []


if __name__ == "__main__":
    solution = Solution()
    print(solution.findSquare([[1, 0, 1], [0, 0, 1], [0, 0, 1]]))
    print(solution.findSquare([[0, 1, 1], [1, 0, 1], [1, 1, 0]]))
