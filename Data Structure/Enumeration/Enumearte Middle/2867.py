from typing import List
from math import isqrt


MX = 10**5 + 1
is_prime = [True] * MX
is_prime[1] = False
for i in range(2, isqrt(MX) + 1):
    if is_prime[i]:
        for j in range(i * i, MX, i):
            is_prime[j] = False


class Solution:
    def countPaths(self, n: int, edges: List[List[int]]) -> int:
        graph = [[] for _ in range(n + 1)]
        for x, y in edges:
            graph[x].append(y)
            graph[y].append(x)

        nodes = []

        def dfs(node: int, parent: int) -> None:
            nodes.append(node)
            for y in graph[node]:
                if y != parent and not is_prime[y]:
                    dfs(y, node)

        ans = 0
        size = [0] * (n + 1)
        for x in range(1, n + 1):
            # 以质数为中间点dfs寻找非质数
            if not is_prime[x]:
                continue
            s = 0
            for y in graph[x]:
                # 已有质数,因此后续不能访问质数
                if is_prime[y]:
                    continue
                if size[y] == 0:
                    nodes.clear()
                    dfs(y, x)
                    # y在遍历过程中遇到的所有非质数节点也是这些非质数节点所能遇到的所有非质数节点,因此一并记录不用再次dfs遍历
                    for visited in nodes:
                        size[visited] = len(nodes)
                # 将质数节点的子节点分为左右两侧,左侧为已经遍历过的,右侧是尚未遍历的
                # 从左侧出发能访问的节点总数为s,本次遍历统计从右侧出发能访问的节点数为size[y]
                # size[y]*s即为从右侧节点出发到左侧节点的组合数
                ans += size[y] * s
                # 完成y的访问后把y也放到质数节点左侧
                s += size[y]
            # 最后,s为质数节点下的合法子节点总数,从质数节点出发,到这些节点的路径都是合法的
            ans += s
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(solution.countPaths(5, [[1, 2], [1, 3], [2, 4], [2, 5]]))
    print(solution.countPaths(6, [[1, 2], [1, 3], [2, 4], [3, 5], [3, 6]]))
