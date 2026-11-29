class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        queue = deque([
            (i, j) 
            for i in range(m) for j in range(n) 
            if grid[i][j] == 2
        ])

        fresh = sum(1 for i in range(m) for j in range(n) if grid[i][j] == 1)

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        time = 0

        while queue and fresh > 0:
            time += 1
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        queue.append((nr, nc))

        return time if fresh == 0 else -1