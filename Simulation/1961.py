class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        temp = ""
        n = len(s)
        for word in words:
            temp += word
            if len(temp) == n:
                if temp == s:
                    return True
                return False
            elif len(temp) > n:
                return False
        return False


if __name__ == "__main__":
    solution = Solution()
    print(solution.isPrefixString("iloveleetcode", ["i", "love", "leetcode", "apples"]))
    print(solution.isPrefixString("iloveleetcode", ["apples", "i", "love", "leetcode"]))
