from typing import List


class Solution:
    """由于题目对i,j,k顺序有要求,所以创建index数组基于元素值排序,然后遍历排序后的idx作为中间值j.
    接着和arr[j]比较,把符合要求的arr[i]和arr[k]分别存入left和right.
    因为遍历顺序是基于排序后的idx,所以得到的left和right也是有序的.
    最后需要遍历left中每一个数,查找到right中和其绝对值<=c的数有几个,使用三指针统计<=x+c和<x-c的个数得到.
    """

    def countGoodTriplets(self, arr: List[int], a: int, b: int, c: int) -> int:
        idx = sorted(range(len(arr)), key=lambda i: arr[i])
        ans = 0

        for j in idx:
            y = arr[j]
            left = [arr[i] for i in idx if i < j and abs(arr[i] - y) <= a]
            right = [arr[k] for k in idx if k > j and abs(arr[k] - y) <= b]
            k1 = k2 = 0
            for num in left:
                while k2 < len(right) and right[k2] <= num + c:
                    k2 += 1
                while k1 < len(right) and right[k1] < num - c:
                    k1 += 1
                ans += k2 - k1
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.countGoodTriplets([3, 0, 1, 1, 9, 7], 7, 2, 3))
    print(solution.countGoodTriplets([1, 1, 2, 2, 3], 0, 0, 1))
