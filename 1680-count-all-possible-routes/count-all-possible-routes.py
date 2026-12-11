from functools import lru_cache
class Solution:
    def countRoutes(self, locations: List[int], start: int, finish: int, fuel: int) -> int:
        MOD = 10**9 + 7
        n = len(locations)
        @lru_cache(None)
        def dp(city, remaining):
            ways = 1 if city == finish else 0
            for nxt in range(n):
                cost = abs(locations[city] - locations[nxt])
                if nxt != city and cost <= remaining:
                    ways = (ways + dp(nxt, remaining - cost)) % MOD
            return ways
        return dp(start, fuel)