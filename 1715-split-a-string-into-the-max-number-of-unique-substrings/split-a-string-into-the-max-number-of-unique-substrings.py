class Solution:
    def maxUniqueSplit(self, s: str) -> int:
        seen = set()
        def backtrack(start):
            if start == len(s):
                return 0
            best = 0
            for end in range(start + 1, len(s) + 1):
                sub = s[start:end]
                if sub not in seen:
                    seen.add(sub)
                    best = max(best, 1 + backtrack(end))
                    seen.remove(sub)
            return best
        return backtrack(0)