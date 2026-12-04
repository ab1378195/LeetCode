class Solution:
    """优化:不用遍历完,遍历到一半即可"""

    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i, ch in enumerate(s):
            if ch == s[n - 1 - i]:
                return i
        return -1


if __name__ == "__main__":
    solution = Solution()
    print(solution.firstMatchingIndex("abcacbd"))
    print(solution.firstMatchingIndex("abc"))
    print(solution.firstMatchingIndex("abcdab"))
