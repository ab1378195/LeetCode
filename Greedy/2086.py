class Solution:
    """可以不用维护集合,维护最近的一个食物位置即可"""

    def minimumBuckets(self, hamsters: str) -> int:
        selection = set()
        n = len(hamsters)
        for i, hamster in enumerate(hamsters):
            if hamster == "H":
                # 看有没有给前面仓鼠准备的食物能使用
                if i - 1 in selection:
                    continue
                else:
                    # 贪心:优先选择后面的位置放食物
                    if i < n - 1 and hamsters[i + 1] == ".":
                        selection.add(i + 1)
                        continue
                    if i > 0 and hamsters[i - 1] == ".":
                        selection.add(i - 1)
                        continue
                    # 前后都不能放食物
                    return -1
        return len(selection)


if __name__ == "__main__":
    solution = Solution()
    print(solution.minimumBuckets("H..H"))
    print(solution.minimumBuckets(".H.H."))
    print(solution.minimumBuckets(".HHH."))
