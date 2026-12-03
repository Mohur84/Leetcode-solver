class Solution:
    def numOfArrays(self, n: int, m: int, k: int) -> int:
        MOD = 10**9 + 7
        dp = [[0] * (m + 1) for _ in range(k + 1)]
        dp[0][0] = 1
        for i in range(n):
            new_dp = [[0] * (m + 1) for _ in range(k + 1)]
            for cost in range(k + 1):
                prefix_sum = 0
                for maximum in range(1, m + 1):
                    if cost > 0:
                        prefix_sum = (
                            prefix_sum + dp[cost - 1][maximum - 1]
                        ) % MOD
                    new_dp[cost][maximum] = (
                        new_dp[cost][maximum] * 0
                        + dp[cost][maximum] * maximum
                        + prefix_sum
                    ) % MOD
            dp = new_dp
        return sum(dp[k]) % MOD