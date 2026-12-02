class Solution:
    def findDiagonalOrder(self, mat: list[list[int]]) -> list[int]:
        m = len(mat)
        n = len(mat[0])
        ans = []
        # k=i+j
        for k in range(m + n - 1):
            # j=k-i
            if k % 2 == 0:
                step = 1
                lower_j = max(0, k - m + 1)
                upper_j = min(n - 1, k)
            else:
                step = -1
                lower_j = min(n - 1, k)
                upper_j = max(0, k - m + 1)
            for j in range(lower_j, upper_j + step, step):
                ans.append(mat[k - j][j])
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.findDiagonalOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
    print(solution.findDiagonalOrder([[1, 2], [3, 4]]))
