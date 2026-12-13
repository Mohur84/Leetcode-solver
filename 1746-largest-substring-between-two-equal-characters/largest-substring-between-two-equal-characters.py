class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        first = {}
        result = -1
        for i, ch in enumerate(s):
            if ch in first:
                result = max(result, i - first[ch] - 1)
            else:
                first[ch] = i
        return result