class Solution:
    def countSubstrings(self, s: str, t: str) -> int:
        m, n = len(s), len(t)
        ans = 0
        for i in range(m):
            for j in range(n):
                left = 0
                while (
                    i + left < m
                    and j + left < n
                    and s[i + left] == t[j + left]
                ):
                    left += 1
                diff = 0
                while i + left < m and j + left < n:
                    if s[i + left] != t[j + left]:
                        diff += 1
                    if diff > 1:
                        break
                    if diff == 1:
                        ans += 1
                    left += 1
        return ans