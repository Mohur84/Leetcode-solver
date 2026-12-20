class Solution:
    def minFlips(self, s: str) -> int:
        n = len(s)
        s = s + s
        diff1 = diff2 = 0
        ans = n
        for i in range(2 * n):
            if s[i] != ('0' if i % 2 == 0 else '1'):
                diff1 += 1
            else:
                diff2 += 1
            if i >= n:
                if s[i - n] != ('0' if (i - n) % 2 == 0 else '1'):
                    diff1 -= 1
                else:
                    diff2 -= 1
            if i >= n - 1:
                ans = min(ans, diff1, diff2)
        return ans