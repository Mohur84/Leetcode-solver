class Solution:
    def minSwaps(self, s: str) -> int:
        ones = s.count('1')
        zeros = len(s) - ones
        if abs(ones - zeros) > 1:
            return -1
        def count_swaps(start):
            mismatches = 0
            for i, ch in enumerate(s):
                expected = str((i + start) % 2)
                if ch != expected:
                    mismatches += 1
            return mismatches // 2
        if ones > zeros:
            return count_swaps(1)
        elif zeros > ones:
            return count_swaps(0)
        else:
            return min(count_swaps(0), count_swaps(1))