class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # A tree has n-1 edges, adding one edge form a cycle and therefore len(edges) is the number of nodes
        n = len(edges)
        parent = [i for i in range(n+1)]
        size = [1 for i in range(n+1)]

        def find(node: int) -> int:
            while node != parent[node]:
                parent[node] = parent[parent[node]] # path compression
                node = parent[node]
            return parent[node]

        def union(a: int, b: int) -> bool: # True if succeed, False if two nodes belong to same component
            parentA = find(a)
            parentB = find(b)

            if parentA == parentB: # same component for a and b
                return False

            # Union by size
            if size[parentA] < size[parentB]:
                parentA, parentB = parentB, parentA

            parent[parentB] = parentA
            size[parentA] += size[parentB]

            return True

        for u, v in edges:
            if not union(u, v):
                return [u,v]


        # NEVER EXECUTES guaranteed to find a loop
        return [u, v]