from collections import Counter


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cnt = sorted(Counter(s).values())
        return sum(cnt[:-k])


if __name__ == "__main__":
    solution = Solution()
    print(solution.minDeletion("abc", 2))
    print(solution.minDeletion("aabb", 2))
    print(solution.minDeletion("yyyzz", 1))
