class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        edges = [
            (abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1]), i, j)
            for i in range(n) for j in range(i+1, n)
        ]

        edges.sort()

        parent = [i for i in range(n)]
        size = [1] * n
        total = 0

        def find(node: int) -> int:
            while node != parent[node]:
                parent[node] = parent[parent[node]]
                node = parent[node]
            return parent[node]

        def union(a: int, b: int) -> bool:
            A, B = find(a), find(b)

            if A == B:
                return False

            if size[A] < size[B]:
                A, B = B, A

            parent[B] = A
            size[A] += size[B]
            return True

        count = 0
        for cost, u, v in edges:
            if union(u,v):
                total += cost
                count += 1
                if count == n-1:
                    break

        return total
            