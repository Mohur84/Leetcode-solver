from functools import lru_cache
from typing import List
class Solution:
    def earliestAndLatest(self, n: int, firstPlayer: int, secondPlayer: int) -> List[int]:
        @lru_cache(None)
        def solve(n, f, s):
            if f + s == n + 1:
                return (1, 1)
            if f + s > n + 1:
                f, s = n + 1 - s, n + 1 - f
            lo, hi = float('inf'), 0
            nxt = (n + 1) // 2
            if s <= nxt:
                fixed, ymax = 0, s - f - 1
            else:
                p = n + 1 - s
                fixed, ymax = n // 2 - p + n % 2, p - f - 1
            for x in range(f):
                for y in range(ymax + 1):
                    nf = x + 1
                    ns = nf + y + fixed + 1
                    a, b = solve(nxt, nf, ns)
                    lo, hi = min(lo, a + 1), max(hi, b + 1)
            return (lo, hi)
        f, s = sorted((firstPlayer, secondPlayer))
        return list(solve(n, f, s))