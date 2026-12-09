class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        st = set(map(tuple, mappings))
        # 在s中枚举和sub长度相同的子串,考虑是否相同或替换后是否相同
        for i in range(len(sub), len(s) + 1):
            # for-else语句可用于检测循环是否没有遇到break正常退出
            for x, y in zip(sub, s[i - len(sub) : i]):
                if x != y and (x, y) not in st:
                    break
            else:
                return True
        return False


if __name__ == "__main__":
    solution = Solution()
    print(
        solution.matchReplacement(
            "fool3e7bar", "leet", [["e", "3"], ["t", "7"], ["t", "8"]]
        )
    )
    print(solution.matchReplacement("fooleetbar", "f00l", [["o", "0"]]))
    print(
        solution.matchReplacement(
            "Fool33tbaR",
            "leetd",
            [["e", "3"], ["t", "7"], ["t", "8"], ["d", "b"], ["p", "b"]],
        )
    )
