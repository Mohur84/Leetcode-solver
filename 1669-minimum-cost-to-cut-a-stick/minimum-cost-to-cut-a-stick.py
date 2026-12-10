from functools import lru_cache
class Solution:
    def minCost(self, n: int, cuts: List[int]) -> int:
        cuts = [0] + sorted(cuts) + [n]
        @lru_cache(None)
        def dp(left, right):
            if right - left <= 1:
                return 0
            return min(
                cuts[right] - cuts[left] + dp(left, mid) + dp(mid, right)
                for mid in range(left + 1, right)
            )
        return dp(0, len(cuts) - 1)