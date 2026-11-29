class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        in_mst = [False] * n
        cost = [float("inf")] * n
        total = 0
        cost[0] = 0

        for _ in range(n+1):
            u = -1

            for v in range(n):
                if not in_mst[v] and(
                    u == -1 or cost[v] < cost[u]
                ):
                    u = v

            in_mst[u] = True
            total += cost[u]
            x, y = points[u]

            for v in range(n):
                x_j, y_j = points[v]
                candidate = abs(x - x_j) + abs(y - y_j)
                cost[v] = min(cost[v], candidate)

        return total