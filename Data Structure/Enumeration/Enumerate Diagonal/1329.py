class Solution:
    def diagonalSort(self, mat: list[list[int]]) -> list[list[int]]:
        m = len(mat)
        n = len(mat[0])
        # k=i-j+n
        for k in range(1, m + n):
            # j=i-k+n
            arr = []
            for j in range(max(n - k, 0), min(m + n - k, n)):
                i = j + k - n
                arr.append(mat[i][j])
            arr.sort()
            index = 0
            for j in range(max(n - k, 0), min(m + n - k, n)):
                i = j + k - n
                mat[i][j] = arr[index]
                index += 1
        return mat


if __name__ == "__main__":
    solution = Solution()
    print(solution.diagonalSort([[3, 3, 1, 1], [2, 2, 1, 2], [1, 1, 1, 2]]))
    print(
        solution.diagonalSort(
            [
                [11, 25, 66, 1, 69, 7],
                [23, 55, 17, 45, 15, 52],
                [75, 31, 36, 44, 58, 8],
                [22, 27, 33, 25, 68, 4],
                [84, 28, 14, 11, 5, 50],
            ]
        )
    )
