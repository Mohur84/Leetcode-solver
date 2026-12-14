from collections import Counter
class Solution:
    def countPairs(self, deliciousness: List[int]) -> int:
        MOD = 10**9 + 7
        freq = Counter()
        ans = 0
        for num in deliciousness:
            for power in range(22):
                ans += freq[(1 << power) - num]
            freq[num] += 1
        return ans % MOD