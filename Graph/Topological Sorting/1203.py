from typing import List
from collections import deque


def topologicalSort(
    g: list[list[int]], in_deg: list[int], sub_nodes: list[int]
) -> list[int]:
    """返回有向图g的节点子集sub_nodes的拓扑序,有环时返回None""" 
    q = deque(x for x in sub_nodes if in_deg[x] == 0)
    topo_order = []
    while q:
        x = q.popleft()
        topo_order.append(x)
        # 节点y依赖x
        for y in g[x]:
            in_deg[y] -= 1
            if in_deg[y] == 0:
                q.append(y)

    if len(topo_order) < len(sub_nodes):
        return None
    return topo_order


class Solution:
    """先考虑将同组的放在一起,然后考虑任务的处理顺序问题。同组之间如果有顺序依赖,组内调换顺序即可。
    如果不同组之间有顺序依赖,则意味着要以组为单位调整顺序。
    """

    def sortItems(
        self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
    ) -> List[int]:
        group_items = [[] for _ in range(m + n)]
        for i, g in enumerate(group):
            # 无归属的组没有组内顺序要求,因此视为独立的组
            if g == -1:
                g = group[i] = m
                m += 1
            group_items[g].append(i)

        # 建图并计算入度
        group_g = [[] for _ in range(m)]
        group_in_deg = [0] * m
        item_g = [[] for _ in range(n)]
        item_in_deg = [0] * n
        for x, items in enumerate(beforeItems):
            gx = group[x]
            for y in items:
                gy = group[y]
                # 组间的依赖关系
                if gx != gy:
                    group_g[gy].append(gx)
                    group_in_deg[gx] += 1
                # 组内的依赖关系
                else:
                    item_g[y].append(x)
                    item_in_deg[x] += 1

        group_order = topologicalSort(group_g, group_in_deg, list(range(m)))
        if group_order is None:
            return []

        ans = []
        for i in group_order:
            item_order = topologicalSort(item_g, item_in_deg, group_items[i])
            if item_order is None:
                return []
            ans += item_order
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(
        solution.sortItems(
            8, 2, [-1, -1, 1, 0, 0, 1, 0, -1], [[], [6], [5], [6], [3, 6], [], [], []]
        )
    )
    print(
        solution.sortItems(
            8, 2, [-1, -1, 1, 0, 0, 1, 0, -1], [[], [6], [5], [6], [3], [], [4], []]
        )
    )
