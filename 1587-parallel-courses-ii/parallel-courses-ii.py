class Solution:
    def minNumberOfSemesters(self, n: int, relations: List[List[int]], k: int) -> int:
        prereq = [0] * n
        for u, v in relations:
            prereq[v - 1] |= 1 << (u - 1)
        dp = [float('inf')] * (1 << n)
        dp[0] = 0
        for mask in range(1 << n):
            if dp[mask] == float('inf'):
                continue
            available = 0
            for i in range(n):
                if not (mask & (1 << i)) and (prereq[i] & mask) == prereq[i]:
                    available |= 1 << i
            if available == 0:
                continue
            if available.bit_count() <= k:
                dp[mask | available] = min(
                    dp[mask | available],
                    dp[mask] + 1
                )
            else:
                subset = available
                while subset:
                    if subset.bit_count() == k:
                        new_mask = mask | subset
                        dp[new_mask] = min(dp[new_mask], dp[mask] + 1)
                    subset = (subset - 1) & available
        return dp[(1 << n) - 1]