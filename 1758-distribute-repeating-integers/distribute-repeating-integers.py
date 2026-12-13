from collections import Counter
from functools import lru_cache
class Solution:
    def canDistribute(self, nums: List[int], quantity: List[int]) -> bool:
        counts = sorted(Counter(nums).values(), reverse=True)
        m = len(quantity)
        total = 1 << m
        subset_sum = [0] * total
        for mask in range(1, total):
            bit = mask & -mask
            i = bit.bit_length() - 1
            subset_sum[mask] = subset_sum[mask ^ bit] + quantity[i]
        @lru_cache(None)
        def dfs(i, mask):
            if mask == 0:
                return True
            if i == len(counts):
                return False
            if dfs(i + 1, mask):
                return True
            sub = mask
            while sub:
                if subset_sum[sub] <= counts[i]:
                    if dfs(i + 1, mask ^ sub):
                        return True
                sub = (sub - 1) & mask
            return False
        return dfs(0, total - 1)