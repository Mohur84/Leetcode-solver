from functools import lru_cache
class Solution:
    def getMaxGridHappiness(self, m: int, n: int, introvertsCount: int, extrovertsCount: int) -> int:
        if n > m:
            m, n = n, m
        pow3 = [3 ** i for i in range(n)]
        states = 3 ** n
        def interaction(a, b):
            if a == 0 or b == 0:
                return 0
            if a == 1 and b == 1:
                return -60
            if a == 2 and b == 2:
                return 40
            return -10
        @lru_cache(None)
        def dp(pos, mask, intro, extro):
            if pos == m * n or (intro == 0 and extro == 0):
                return 0
            r, c = divmod(pos, n)
            best = dp(pos + 1, (mask * 3) % states, intro, extro)
            for person in (1, 2):
                if person == 1 and intro == 0:
                    continue
                if person == 2 and extro == 0:
                    continue
                score = 120 if person == 1 else 40
                up = mask // pow3[n - 1]
                left = mask % 3 if c > 0 else 0
                score += interaction(person, up)
                score += interaction(person, left)
                next_mask = (mask * 3 + person) % states
                best = max(
                    best,
                    score + dp(
                        pos + 1,
                        next_mask,
                        intro - (person == 1),
                        extro - (person == 2)
                    )
                )
            return best
        return dp(0, 0, introvertsCount, extrovertsCount)