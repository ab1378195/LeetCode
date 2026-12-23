class Solution:
    """有些动态规划的思想在,也可以考虑计算出[0,i-1]的字符串引力,然后通过考虑s[i]是否在[0,i-1]出现过得到[0,i]的引力."""

    def appealSum(self, s: str) -> int:
        positions = [-1] * 26
        ord_a = ord("a")
        ans = 0
        for i, ch in enumerate(s):
            # 记录每个字母最新出现的索引位置
            positions[ord(ch) - ord_a] = i

            # 对于以i结尾的所有子数组,考虑字符c,则含有c的子数组即为左端点是0,1,...,positions[c],即positions[c]+1个.
            # 因此,字符c在这一批子数组中对答案的贡献为positions[c]+1.
            ans += sum(positions) + 26
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.appealSum("abbca"))
    print(solution.appealSum("code"))
