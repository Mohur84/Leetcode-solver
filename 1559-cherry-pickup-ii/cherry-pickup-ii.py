from functools import lru_cache
class Solution:
    def cherryPickup(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        @lru_cache(None)
        def dp(row, col1, col2):
            if col1 < 0 or col1 >= n or col2 < 0 or col2 >= n:
                return float('-inf')
            cherries = grid[row][col1]
            if col1 != col2:
                cherries += grid[row][col2]
            if row == m - 1:
                return cherries
            best = 0
            for d1 in (-1, 0, 1):
                for d2 in (-1, 0, 1):
                    best = max(best, dp(row + 1, col1 + d1, col2 + d2))
            return cherries + best
        return dp(0, 0, n - 1)