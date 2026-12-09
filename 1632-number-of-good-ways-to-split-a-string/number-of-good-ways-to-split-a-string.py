from collections import Counter
class Solution:
    def numSplits(self, s: str) -> int:
        left = set()
        right = Counter(s)
        result = 0
        for ch in s[:-1]:
            left.add(ch)
            right[ch] -= 1
            if right[ch] == 0:
                del right[ch]
            if len(left) == len(right):
                result += 1
        return result