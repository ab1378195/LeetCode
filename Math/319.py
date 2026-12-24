from math import isqrt


class Solution:
    """若灯泡最后是亮着的,则说明其有奇数个因数.若一个数x有因数d,则x/d也是因数,会一一对应.
    除非该数x是完全平方数,因数d=sqrt(x)没有可配对的数.所以本题实质上是找完全平方数的数量.
    """

    def bulbSwitch(self, n: int) -> int:
        # 统计n内完全平方数的数目等价于统计n内有几个数平方后仍在k的范围内,即sqrt(n)向下取整
        return isqrt(n)


if __name__ == "__main__":
    solution = Solution()
    print(solution.bulbSwitch(3))
    print(solution.bulbSwitch(0))
    print(solution.bulbSwitch(1))
