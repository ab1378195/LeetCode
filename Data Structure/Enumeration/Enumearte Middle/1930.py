class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        n = len(s)
        ord_a = ord("a")

        suf_cnt = [0] * 26
        suf = 0
        for ch in s[1:]:
            ch = ord(ch) - ord_a
            suf_cnt[ch] += 1
            suf |= 1 << ch

        pre = 0
        ans = [0] * 26
        for i in range(1, n - 1):
            mid = ord(s[i]) - ord_a
            suf_cnt[mid] -= 1
            if suf_cnt[mid] == 0:
                suf ^= 1 << mid
            pre |= 1 << (ord(s[i - 1]) - ord_a)
            ans[mid] |= pre & suf
        return sum(mask.bit_count() for mask in ans)


if __name__ == "__main__":
    solution = Solution()
    print(solution.countPalindromicSubsequence("aabca"))
    print(solution.countPalindromicSubsequence("adc"))
    print(solution.countPalindromicSubsequence("bbcbaba"))
