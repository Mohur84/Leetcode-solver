class Solution:
    def maxProductPath(self, grid: List[List[int]]) -> int:
        MOD = 10**9 + 7
        m, n = len(grid), len(grid[0])
        max_dp = [[0] * n for _ in range(m)]
        min_dp = [[0] * n for _ in range(m)]
        max_dp[0][0] = min_dp[0][0] = grid[0][0]
        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue
                values = []
                if i > 0:
                    values.extend([
                        max_dp[i - 1][j] * grid[i][j],
                        min_dp[i - 1][j] * grid[i][j]
                    ])
                if j > 0:
                    values.extend([
                        max_dp[i][j - 1] * grid[i][j],
                        min_dp[i][j - 1] * grid[i][j]
                    ])
                max_dp[i][j] = max(values)
                min_dp[i][j] = min(values)
        result = max_dp[-1][-1]
        return result % MOD if result >= 0 else -1