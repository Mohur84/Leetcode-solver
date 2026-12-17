class Solution:
    def minSideJumps(self, obstacles: list[int]) -> int:
        INF=float('inf')
        dp=[1, 0, 1]
        for obstacle in obstacles[1:]:
            for lane in range(3):
                if obstacle==lane+1:
                    dp[lane]=INF
            min_jumps=min(dp)
            for lane in range(3):
                if obstacle!=lane+1:
                    dp[lane]=min(dp[lane], min_jumps+1)
        return min(dp)