from heapq import nlargest


class Solution:
    def maximumScore(self, scores: list[int], edges: list[list[int]]) -> int:
        graph = [[] for _ in range(len(scores))]
        for x, y in edges:
            graph[x].append((scores[y], y))
            graph[y].append((scores[x], x))
        # 预处理每个图节点,如果连接了超过3个节点,只选出分数最大的3个节点作为备选
        for i, vs in enumerate(graph):
            if len(vs) > 3:
                graph[i] = nlargest(3, vs)

        ans = -1
        # 题目要求考虑长度为4的路径的分数最大值,即a-x-y-b,枚举中间的边x-y
        for x, y in edges:
            for score_a, a in graph[x]:
                for score_b, b in graph[y]:
                    if a != y and b != x and a != b:
                        ans = max(ans, score_a + scores[x] + scores[y] + score_b)
        return ans


if __name__ == "__main__":
    solution = Solution()
    print(
        solution.maximumScore(
            [5, 2, 9, 8, 4], [[0, 1], [1, 2], [2, 3], [0, 2], [1, 3], [2, 4]]
        )
    )
    print(
        solution.maximumScore([9, 20, 6, 4, 11, 12], [[0, 3], [5, 3], [2, 4], [1, 3]])
    )
