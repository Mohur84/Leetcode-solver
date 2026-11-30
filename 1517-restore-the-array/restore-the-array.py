class Solution:
    def numberOfArrays(self, s: str, k: int) -> int:
        MOD = 10**9 + 7
        n = len(s)
        dp = [0] * (n + 1)
        dp[0] = 1
        max_len = len(str(k))
        for i in range(1, n + 1):
            for length in range(1, max_len + 1):
                j = i - length
                if j < 0:
                    break
                if s[j] == '0':
                    continue
                num = int(s[j:i])
                if num > k:
                    continue
                dp[i] = (dp[i] + dp[j]) % MOD
        return dp[n]