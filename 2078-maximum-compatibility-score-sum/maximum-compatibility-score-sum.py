from functools import lru_cache
class Solution:
    def maxCompatibilitySum(self, students: List[List[int]], mentors: List[List[int]]) -> int:
        m = len(students)
        scores = [[
            sum(a == b for a, b in zip(students[i], mentors[j]))
            for j in range(m)
        ] for i in range(m)]
        @lru_cache(None)
        def dp(i, mask):
            if i == m:
                return 0
            best = 0
            for j in range(m):
                if not (mask & (1 << j)):
                    best = max(
                        best,
                        scores[i][j] + dp(i + 1, mask | (1 << j))
                    )
            return best
        return dp(0, 0)