from collections import Counter
class Solution:
    def findLeastNumOfUniqueInts(self, arr: List[int], k: int) -> int:
        counts = sorted(Counter(arr).values())
        unique = len(counts)
        for count in counts:
            if k >= count:
                k -= count
                unique -= 1
            else:
                break
        return unique