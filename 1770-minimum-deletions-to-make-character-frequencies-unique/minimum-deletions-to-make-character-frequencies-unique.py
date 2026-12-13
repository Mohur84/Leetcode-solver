class Solution:
    def minDeletions(self, s: str) -> int:
        from collections import Counter
        used = set()
        deletions = 0
        for freq in Counter(s).values():
            while freq > 0 and freq in used:
                freq -= 1
                deletions += 1
            used.add(freq)
        return deletions