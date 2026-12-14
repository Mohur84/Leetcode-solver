from functools import lru_cache
from collections import Counter
class Solution:
    def minimumIncompatibility(self, nums: List[int], k: int) -> int:
        n = len(nums)
        size = n // k
        freq = Counter(nums)
        if any(count > k for count in freq.values()):
            return -1
        valid = []
        for mask in range(1 << n):
            if mask.bit_count() != size:
                continue
            values = [nums[i] for i in range(n) if mask & (1 << i)]
            if len(set(values)) == size:
                valid.append((mask, max(values) - min(values)))
        @lru_cache(None)
        def dp(mask):
            if mask == (1 << n) - 1:
                return 0
            first = next(i for i in range(n) if not (mask & (1 << i)))
            best = float('inf')
            for sub, cost in valid:
                if sub & (1 << first) and not (sub & mask):
                    best = min(best, cost + dp(mask | sub))
            return best
        ans = dp(0)
        return -1 if ans == float('inf') else ans