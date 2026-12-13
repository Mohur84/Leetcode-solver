class Solution:
    def numWays(self, words: List[str], target: str) -> int:
        MOD = 10**9 + 7
        m = len(words[0])
        n = len(target)
        freq = [[0] * 26 for _ in range(m)]
        for word in words:
            for i, ch in enumerate(word):
                freq[i][ord(ch) - ord('a')] += 1
        dp = [0] * (n + 1)
        dp[0] = 1
        for i in range(m):
            for j in range(n - 1, -1, -1):
                count = freq[i][ord(target[j]) - ord('a')]
                dp[j + 1] = (dp[j + 1] + dp[j] * count) % MOD
        return dp[n]