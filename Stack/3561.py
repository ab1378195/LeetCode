from string import ascii_lowercase

lc = ascii_lowercase
mp = {b: lc[i - 1] + lc[(i + 1) % 26] for i, b in enumerate(lc)}


class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for b in s:
            if st and st[-1] in mp[b]:
                st.pop()
            else:
                st.append(b)
        return "".join(st)


if __name__ == "__main__":
    solution = Solution()
    print(solution.resultingString("abc"))
    print(solution.resultingString("adcb"))
    print(solution.resultingString("zadb"))
    print(solution.resultingString("fghji"))
