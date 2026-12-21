from functools import cache


class Solution:
    """本题中连续数字存在多种组合的可能,使用dfs暴力搜索所有的可能.
    匹配过程中如果匹配到了数字,会需要进行展开并涉及到切换字符串进行匹配,因此dfs中有三个参数.
    i代表已将字符串s1的0~i-1全部展开完毕,j代表已将字符串s2的0~j-1全部展开完毕,
    d是s1的展开长度减去s2的展开长度,用于判断该用哪个字符串匹配另一个.
    """

    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @cache
        def dfs(i: int, j: int, d: int) -> bool:
            # 当两字符串均完全展开后,若展开长度完全一致,说明匹配成功
            if i == n and j == m:
                return d == 0

            # 展开s1的数字
            if i < n and s1[i].isdigit():
                x = 0
                # 假设[i,r]为连续的数字,使用k枚举i~r从而枚举以i开头,k结尾的数字组合可能.
                # 当k<r时,[k+1,r]部分的数字由子递归继续枚举各种可能.
                k = i
                while k < n and s1[k].isdigit():
                    x = x * 10 + int(s1[k])
                    # 将[i,k]的连续数字视作了一个数字,即把s1[0,k]全部展开了,增加的展开长度即为这个数字
                    if dfs(k + 1, j, d + x):
                        return True
                    k += 1
                # 任何展开方式都无法匹配
                return False

            # 同理,展开s2的数字
            if j < m and s2[j].isdigit():
                x = 0
                k = j
                while k < m and s2[k].isdigit():
                    x = x * 10 + int(s2[k])
                    if dfs(i, k + 1, d - x):
                        return True
                    k += 1
                return False

            # s1[i]和s2[j]均为字母
            # 此时s2的展开长度更长,说明有数字可用于匹配,消耗掉s2的数字,无论s1是什么字符都能被匹配掉
            if d < 0:
                return i < n and dfs(i + 1, j, d + 1)
            # 同理,s1有数字可匹配掉s2当前的任意字符
            if d > 0:
                return j < m and dfs(i, j + 1, d - 1)
            # 此时d=0,两字符串展开长度相等,且当前都为字母,因此必须为相同字母才能匹配成功
            return i < n and j < m and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)


if __name__ == "__main__":
    solution = Solution()
    print(solution.possiblyEquals("internationalization", "i18n"))
    print(solution.possiblyEquals("l123e", "44"))
    print(solution.possiblyEquals("a5b", "c5b"))
    print(solution.possiblyEquals("112s", "g841"))
    print(solution.possiblyEquals("ab", "a2"))
