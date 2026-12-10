class Solution:
    def longestAwesome(self, s: str) -> int:
        first = {0: -1}
        mask = 0
        result = 0
        for i, ch in enumerate(s):
            mask ^= 1 << int(ch)
            if mask in first:
                result = max(result, i - first[mask])
            else:
                first[mask] = i
            for digit in range(10):
                new_mask = mask ^ (1 << digit)
                if new_mask in first:
                    result = max(result, i - first[new_mask])
        return result