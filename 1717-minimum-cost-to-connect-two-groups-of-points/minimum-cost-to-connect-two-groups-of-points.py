from functools import lru_cache
class Solution:
    def connectTwoGroups(self, cost: List[List[int]]) -> int:
        m, n = len(cost), len(cost[0])
        min_cost = [min(cost[i][j] for i in range(m)) for j in range(n)]
        @lru_cache(None)
        def dp(i, mask):
            if i == m:
                total = 0
                for j in range(n):
                    if not (mask & (1 << j)):
                        total += min_cost[j]
                return total
            result = float('inf')
            for j in range(n):
                result = min(
                    result,
                    cost[i][j] + dp(i + 1, mask | (1 << j))
                )
            return result
        return dp(0, 0)