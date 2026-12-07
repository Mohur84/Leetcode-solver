from collections import Counter
class Solution:
    def canArrange(self, arr: List[int], k: int) -> bool:
        remainder_count = Counter(x % k for x in arr)
        if remainder_count[0] % 2 != 0:
            return False
        for r in range(1, k):
            if remainder_count[r] != remainder_count[k - r]:
                return False
        return True