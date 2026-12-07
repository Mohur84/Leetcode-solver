from functools import lru_cache
class Solution:
    def minDistance(self, houses: List[int], k: int) -> int:
        houses.sort()
        n = len(houses)
        cost = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                mid = (i + j) // 2
                cost[i][j] = sum(abs(houses[x] - houses[mid]) for x in range(i, j + 1))
        @lru_cache(None)
        def dp(i, boxes):
            if i == n:
                return 0 if boxes == 0 else float('inf')
            if boxes == 0 or n - i < boxes:
                return float('inf')
            ans = float('inf')
            for j in range(i, n):
                ans = min(ans, cost[i][j] + dp(j + 1, boxes - 1))
            return ans
        return dp(0, k)