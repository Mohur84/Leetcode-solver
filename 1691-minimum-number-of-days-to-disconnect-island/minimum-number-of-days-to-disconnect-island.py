class Solution:
    def minDays(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        def count_islands():
            visited = set()
            def dfs(r, c):
                if (
                    r < 0 or r >= m or
                    c < 0 or c >= n or
                    grid[r][c] == 0 or
                    (r, c) in visited
                ):
                    return
                visited.add((r, c))
                dfs(r + 1, c)
                dfs(r - 1, c)
                dfs(r, c + 1)
                dfs(r, c - 1)
            islands = 0
            for r in range(m):
                for c in range(n):
                    if grid[r][c] == 1 and (r, c) not in visited:
                        islands += 1
                        dfs(r, c)
            return islands
        if count_islands() != 1:
            return 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    grid[r][c] = 0
                    if count_islands() != 1:
                        return 1
                    grid[r][c] = 1
        return 2