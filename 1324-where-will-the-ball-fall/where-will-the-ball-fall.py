class Solution:
    def findBall(self, grid: List[List[int]]) -> List[int]:
        m, n = len(grid), len(grid[0])
        result = []
        for col in range(n):
            c = col
            for r in range(m):
                next_col = c + grid[r][c]
                if next_col < 0 or next_col >= n or grid[r][c] != grid[r][next_col]:
                    c = -1
                    break
                c = next_col
            result.append(c)
        return result