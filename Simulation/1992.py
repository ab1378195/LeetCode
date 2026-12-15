class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ans = []
        m = len(land)
        n = len(land[0])
        for i, row in enumerate(land):
            for j, x in enumerate(row):
                # 当前位置为1且左侧和上侧为0才是矩形左上角
                if x == 0 or j and row[j - 1] or i and land[i - 1][j]:
                    continue
                r = i
                while r + 1 < m and land[r + 1][j]:
                    r += 1
                c = j
                while c + 1 < n and land[r][c + 1]:
                    c += 1
                ans.append([i, j, r, c])
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.findFarmland([[1, 0, 0], [0, 1, 1], [0, 1, 1]]))
    print(solution.findFarmland([[1, 1], [1, 1]]))
    print(solution.findFarmland([[0]]))
