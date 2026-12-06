from functools import lru_cache
class Solution:
    def ways(self, pizza: List[str], k: int) -> int:
        MOD = 10**9 + 7
        m, n = len(pizza), len(pizza[0])
        apples = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                apples[i][j] = (
                    apples[i + 1][j]
                    + apples[i][j + 1]
                    - apples[i + 1][j + 1]
                    + (pizza[i][j] == 'A')
                )
        @lru_cache(None)
        def dp(r, c, cuts):
            if cuts == 1:
                return 1 if apples[r][c] > 0 else 0
            result = 0
            for nr in range(r + 1, m):
                if apples[r][c] - apples[nr][c] > 0:
                    result += dp(nr, c, cuts - 1)
            for nc in range(c + 1, n):
                if apples[r][c] - apples[r][nc] > 0:
                    result += dp(r, nc, cuts - 1)
            return result % MOD
        return dp(0, 0, k)