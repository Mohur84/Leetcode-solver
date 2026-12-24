class Solution:
    def countPalindromicSubsequence(self, s: str) -> int:
        first = {}
        last = {}
        for i, ch in enumerate(s):
            if ch not in first:
                first[ch] = i
            last[ch] = i
        ans = 0
        for ch in first:
            if last[ch] - first[ch] > 1:
                ans += len(set(s[first[ch] + 1:last[ch]]))
        return ans