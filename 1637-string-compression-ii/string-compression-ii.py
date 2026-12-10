from functools import lru_cache
class Solution:
    def getLengthOfOptimalCompression(self, s: str, k: int) -> int:
        n = len(s)
        @lru_cache(None)
        def dp(i, k):
            if k < 0:
                return float('inf')
            if i >= n or n - i <= k:
                return 0
            result = dp(i + 1, k - 1)
            count = 0
            deletions = 0
            for j in range(i, n):
                if s[j] == s[i]:
                    count += 1
                else:
                    deletions += 1
                if deletions > k:
                    break
                encoded_length = 1
                if count >= 2:
                    encoded_length += len(str(count))
                result = min(
                    result,
                    encoded_length + dp(j + 1, k - deletions)
                )
            return result
        return dp(0, k)