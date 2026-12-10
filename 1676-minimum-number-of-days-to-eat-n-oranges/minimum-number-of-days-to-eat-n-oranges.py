from functools import lru_cache
class Solution:
    def minDays(self, n: int) -> int:
        @lru_cache(None)
        def dp(x):
            if x <= 1:
                return x
            return min(
                x % 2 + 1 + dp(x // 2),
                x % 3 + 1 + dp(x // 3)
            )
        return dp(n)