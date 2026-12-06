from functools import lru_cache
class Solution:
    def minCost(self, houses: List[int], cost: List[List[int]], m: int, n: int, target: int) -> int:
        INF = float('inf')
        @lru_cache(None)
        def dp(i, prev_color, neighborhoods):
            if neighborhoods > target:
                return INF
            if i == m:
                return 0 if neighborhoods == target else INF
            if houses[i] != 0:
                color = houses[i]
                new_neighborhoods = neighborhoods + (color != prev_color)
                return dp(i + 1, color, new_neighborhoods)
            ans = INF
            for color in range(1, n + 1):
                new_neighborhoods = neighborhoods + (color != prev_color)
                ans = min(
                    ans,
                    cost[i][color - 1] + dp(i + 1, color, new_neighborhoods)
                )
            return ans
        result = dp(0, 0, 0)
        return -1 if result == INF else result