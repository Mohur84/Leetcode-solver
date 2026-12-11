from bisect import bisect_left
from functools import cache
from itertools import accumulate
from typing import List
class Solution:
    def stoneGameV(self, stoneValue: List[int]) -> int:
        prefix = list(accumulate(stoneValue, initial=0))
        @cache
        def stoner(left: int, right: int) -> int:
            if left == right:
                return 0
            if left + 1 == right:
                return min(stoneValue[left], stoneValue[right])
            total = prefix[right + 1] - prefix[left]
            pivot = bisect_left(
                prefix,
                prefix[left] + total / 2,
                left + 1,
                right + 1
            )
            ans = 0
            for p in (pivot - 1, pivot):
                if not left < p <= right:
                    continue
                lsum = prefix[p] - prefix[left]
                rsum = total - lsum
                if lsum <= rsum:
                    ans = max(ans, lsum + stoner(left, p - 1))
                if rsum <= lsum:
                    ans = max(ans, rsum + stoner(p, right))
            p = pivot - 2
            while p > left:
                lsum = prefix[p] - prefix[left]
                if 2 * lsum <= ans:
                    break
                ans = max(ans, lsum + stoner(left, p - 1))
                p -= 1
            p = pivot + 1
            while p <= right:
                rsum = total - (prefix[p] - prefix[left])
                if 2 * rsum <= ans:
                    break
                ans = max(ans, rsum + stoner(p, right))
                p += 1
            return ans
        return stoner(0, len(stoneValue) - 1)