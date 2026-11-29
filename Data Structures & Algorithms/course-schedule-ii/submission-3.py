class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = defaultdict(list)
        state = [0] * numCourses
        order = []

        for course, prereq in prerequisites:
            adj[course].append(prereq)

        def dfs(node: int) -> bool:
            if state[node] == 1:
                return False

            if state[node] == 2:
                return True

            state[node] = 1

            for c in adj[node]:
                if not dfs(c):
                    return False

            state[node] = 2
            order.append(node)
            return True

        for i in range(numCourses):
            if not dfs(i):
                return []

        return order