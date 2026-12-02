from typing import List


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        graph = [[] for _ in range(n)]
        for x, y in pairs:
            graph[x].append(y)
            graph[y].append(x)

        def dfs(node: int) -> None:
            if node in visited:
                return
            visited.add(node)
            indicies.append(node)
            arr.append(s[node])
            for next in graph[node]:
                if next not in visited:
                    dfs(next)

        visited = set()
        ans = [""] * n
        for i in range(n):
            if i not in visited:
                # 该路径所有节点在字符串中的索引
                indicies = []
                # 该路径所有节点的字符
                arr = []
                dfs(i)
                arr.sort()
                indicies.sort()
                for index, ch in zip(indicies, arr):
                    ans[index] = ch
        return "".join(ans)


if __name__ == "__main__":
    solution = Solution()
    print(solution.smallestStringWithSwaps("dcab", [[0, 3], [1, 2]]))
    print(solution.smallestStringWithSwaps("dcab", [[0, 3], [1, 2], [0, 2]]))
    print(solution.smallestStringWithSwaps("cba", [[0, 1], [1, 2]]))
