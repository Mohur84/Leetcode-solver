class Solution:
    def numWays(self, s: str) -> int:
        MOD = 10**9 + 7
        ones = s.count('1')
        n = len(s)
        if ones % 3 != 0:
            return 0
        if ones == 0:
            return ((n - 1) * (n - 2) // 2) % MOD
        target = ones // 3
        first = second = 0
        count = 0
        for ch in s:
            if ch == '1':
                count += 1
            if count == target:
                first += 1
            elif count == 2 * target:
                second += 1
        return (first * second) % MOD