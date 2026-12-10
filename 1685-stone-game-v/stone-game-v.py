from functools import lru_cache
from bisect import bisect_left
class Solution:
    def stoneGameV(self, stoneValue: List[int]) -> int:
        n = len(stoneValue)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + stoneValue[i]
        @lru_cache(None)
        def dp(left, right):
            if left == right:
                return 0
            total = prefix[right + 1] - prefix[left]
            best = 0
            for mid in range(left, right):
                left_sum = prefix[mid + 1] - prefix[left]
                right_sum = total - left_sum
                if left_sum <= right_sum:
                    best = max(best, left_sum + dp(left, mid))
                if right_sum <= left_sum:
                    best = max(best, right_sum + dp(mid + 1, right))
            return best
        return dp(0, n - 1)