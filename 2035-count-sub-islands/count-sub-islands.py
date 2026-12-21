class Solution:
    def countSubIslands(self, grid1: List[List[int]], grid2: List[List[int]]) -> int:
        m, n = len(grid2), len(grid2[0])
        visited = [[False] * n for _ in range(m)]
        def dfs(r, c):
            stack = [(r, c)]
            visited[r][c] = True
            valid = True
            while stack:
                x, y = stack.pop()
                if grid1[x][y] == 0:
                    valid = False
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if (0 <= nx < m and 0 <= ny < n
                            and grid2[nx][ny] == 1
                            and not visited[nx][ny]):
                        visited[nx][ny] = True
                        stack.append((nx, ny))
            return valid
        ans = 0
        for i in range(m):
            for j in range(n):
                if grid2[i][j] == 1 and not visited[i][j]:
                    if dfs(i, j):
                        ans += 1
        return ans