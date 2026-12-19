class Solution:
    def minSkips(self, dist: List[int], speed: int, hoursBefore: int) -> int:
        n = len(dist)
        INF = float('inf')
        dp = [INF] * (n + 1)
        dp[0] = 0
        for i in range(n):
            ndp = [INF] * (n + 1)
            for skips in range(i + 1):
                if dp[skips] == INF:
                    continue
                travel = dp[skips] + dist[i]
                if i == n - 1:
                    ndp[skips] = min(ndp[skips], travel)
                else:
                    rounded = ((travel + speed - 1) // speed) * speed
                    ndp[skips] = min(ndp[skips], rounded)
                    ndp[skips + 1] = min(
                        ndp[skips + 1],
                        travel
                    )
            dp = ndp
        limit = hoursBefore * speed
        for skips in range(n + 1):
            if dp[skips] <= limit:
                return skips
        return -1