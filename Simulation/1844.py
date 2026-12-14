class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = ""
        base_a = ord("a")
        for i in range(1, len(s), 2):
            old_ch = s[i - 1]
            new_ch = (ord(old_ch) - base_a + int(s[i])) % 26 + base_a
            ans += old_ch + chr(new_ch)
        return ans if len(s) % 2 == 0 else ans + s[-1]


if __name__ == "__main__":
    solution = Solution()
    print(solution.replaceDigits("a1c1e1"))
    print(solution.replaceDigits("a1b2c3d4e"))
