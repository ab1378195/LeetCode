from typing import List


class Solution:
    def findDiagonalOrder(self, nums: List[List[int]]) -> List[int]:
        # 遍历每个数,然后根据该数所在的i,j将其放到对应的对角线位置
        diagonals = []
        ans = []
        for i, row in enumerate(nums):
            for j, num in enumerate(row):
                k = i + j
                if k >= len(diagonals):
                    diagonals.append([])
                diagonals[k].append(num)
        for diagonal in diagonals:
            for num in diagonal[::-1]:
                ans.append(num)
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.findDiagonalOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
    print(
        solution.findDiagonalOrder(
            [[1, 2, 3, 4, 5], [6, 7], [8], [9, 10, 11], [12, 13, 14, 15, 16]]
        )
    )
    print(solution.findDiagonalOrder([[1, 2, 3], [4], [5, 6, 7], [8], [9, 10, 11]]))
    print(solution.findDiagonalOrder([[1, 2, 3, 4, 5, 6]]))
