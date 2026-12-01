from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lcm_ab = lcm(a, b)
        lcm_ac = lcm(a, c)
        lcm_bc = lcm(b, c)
        lcm_abc = lcm(lcm_ab, c)

        def check(x: int) -> bool:
            return (
                x // a
                + x // b
                + x // c
                - x // lcm_ab
                - x // lcm_ac
                - x // lcm_bc
                + x // lcm_abc
                >= n
            )

        left = 0
        right = min(min(a, b, c) * n, 2_000_000_000)
        while left + 1 < right:
            mid = (left + right) // 2
            if check(mid):
                right = mid
            else:
                left = mid
        return right


if __name__ == "__main__":
    solution = Solution()
    print(solution.nthUglyNumber(3, 2, 3, 5))
    print(solution.nthUglyNumber(4, 2, 3, 4))
    print(solution.nthUglyNumber(5, 2, 11, 13))
