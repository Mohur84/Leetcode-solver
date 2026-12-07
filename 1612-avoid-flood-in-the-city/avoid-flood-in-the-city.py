from bisect import bisect_right
from collections import defaultdict
class Solution:
    def avoidFlood(self, rains: List[int]) -> List[int]:
        dry_days = []
        full_lakes = {}
        result = [1] * len(rains)
        for i, lake in enumerate(rains):
            if lake == 0:
                dry_days.append(i)
                continue
            result[i] = -1
            if lake in full_lakes:
                prev = full_lakes[lake]
                idx = bisect_right(dry_days, prev)
                if idx == len(dry_days):
                    return []
                dry_day = dry_days.pop(idx)
                result[dry_day] = lake
            full_lakes[lake] = i
        return result