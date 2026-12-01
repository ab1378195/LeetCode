from typing import List
from functools import cache


class Solution:
    def countPairsOfConnectableServers(
        self, edges: List[List[int]], signalSpeed: int
    ) -> List[int]:
        n = len(edges) + 1
        graph = [[] for _ in range(n)]
        for x, y, w in edges:
            graph[x].append((y, w))
            graph[y].append((x, w))

        @cache
        def dfs(node: int, parent: int, distance: int) -> int:
            cnt = 0 if distance else 1
            for y, w in graph[node]:
                if y != parent:
                    cnt += dfs(y, node, (w + distance) % signalSpeed)
            return cnt

        ans = [0] * n
        for i, gi in enumerate(graph):
            if len(gi) == 1:
                continue
            s = 0
            for y, w in gi:
                cnt = dfs(y, i, w % signalSpeed)
                ans[i] += s * cnt
                s += cnt
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(
        solution.countPairsOfConnectableServers(
            [[0, 1, 1], [1, 2, 5], [2, 3, 13], [3, 4, 9], [4, 5, 2]], 1
        )
    )
    print(
        solution.countPairsOfConnectableServers(
            [[0, 6, 3], [6, 5, 3], [0, 3, 1], [3, 2, 7], [3, 1, 6], [3, 4, 2]], 3
        )
    )
