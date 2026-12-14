class Solution:
    def stoneGameVII(self, stones: List[int]) -> int:
        n = len(stones)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + stones[i]
        dp = [0] * n
        for i in range(n - 2, -1, -1):
            for j in range(i + 1, n):
                remove_left = prefix[j + 1] - prefix[i + 1] - dp[j]
                remove_right = prefix[j] - prefix[i] - dp[j - 1]
                dp[j] = max(remove_left, remove_right)
        return dp[n - 1]