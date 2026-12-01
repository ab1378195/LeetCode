from typing import List
from math import inf


class Solution:
    def shortestMatchingSubstring(self, s: str, p: str) -> int:
        def kmp_search(s: str, p: str) -> List[int]:
            # 对于空串,认为所有位置都可匹配,特别注意要+1来应对可能在末尾的情况(如s=fl,p=fl**)
            if not p:
                return list(range(len(s) + 1))

            def calc_pi(p: str) -> List[int]:
                pi = [0] * len(p)
                cnt = 0
                for i in range(1, len(p)):
                    v = p[i]
                    while cnt > 0 and p[cnt] != v:
                        cnt = pi[cnt - 1]
                    if p[cnt] == v:
                        cnt += 1
                    pi[i] = cnt
                return pi

            pi = calc_pi(p)
            pos = []
            cnt = 0
            for i, v in enumerate(s):
                while cnt > 0 and p[cnt] != v:
                    cnt = pi[cnt - 1]
                if p[cnt] == v:
                    cnt += 1
                if cnt == len(p):
                    pos.append(i - len(p) + 1)
                    cnt = pi[cnt - 1]
            return pos

        p1, p2, p3 = p.split("*")
        pos1 = kmp_search(s, p1)
        pos2 = kmp_search(s, p2)
        pos3 = kmp_search(s, p3)
        ans = inf
        i = k = 0
        for j in pos2:
            while k < len(pos3) and pos3[k] < j + len(p2):
                k += 1
            # 右边没有符合要求的匹配字符串
            if k==len(pos3):
                break
            while i < len(pos1) and pos1[i] <= j - len(p1):
                i += 1
            if i > 0:
                ans = min(ans, pos3[k] + len(p3) - pos1[i - 1])
        return -1 if ans == inf else ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.shortestMatchingSubstring("abaacbaecebce", "ba*c*ce"))
    print(solution.shortestMatchingSubstring("baccbaadbc", "cc*baa*adb"))
    print(solution.shortestMatchingSubstring("a", "**"))
    print(solution.shortestMatchingSubstring("madlogic", "*adlogi*"))
