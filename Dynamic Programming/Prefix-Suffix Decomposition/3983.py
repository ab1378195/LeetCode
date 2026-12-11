class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        # suf[i]是s[i]能在t中匹配到的最后一个字符
        suf = [0] * (n + 1)
        suf[n] = m
        j = m
        for i in range(n - 1, -1, -1):
            j -= 1
            while j >= 0 and t[j] != s[i]:
                j -= 1
            suf[i] = j
        # 已经是t的子序列
        if suf[0] > 0:
            return True

        pre = -1
        for i, ch in enumerate(s):
            # 前缀和后缀之间需要有一个空位来放置替换的字符
            if suf[i + 1] - pre > 1:
                return True
            pre += 1
            while pre < m and t[pre] != ch:
                pre += 1
        return False


if __name__ == "__main__":
    solution = Solution()
    print(solution.canMakeSubsequence("cat", "chat"))
    print(solution.canMakeSubsequence("plane", "apple"))
