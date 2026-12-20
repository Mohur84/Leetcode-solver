from bisect import bisect_right
class Solution:
    def minWastedSpace(self, packages: List[int], boxes: List[List[int]]) -> int:
        MOD = 10**9 + 7
        packages.sort()
        prefix = [0]
        for p in packages:
            prefix.append(prefix[-1] + p)
        ans = float('inf')
        n = len(packages)
        for box_set in boxes:
            box_set.sort()
            if box_set[-1] < packages[-1]:
                continue
            wasted = 0
            prev = 0
            for size in box_set:
                idx = bisect_right(packages, size, prev)
                wasted += size * (idx - prev) - (prefix[idx] - prefix[prev])
                prev = idx
                if prev == n:
                    break
            ans = min(ans, wasted)
        return -1 if ans == float('inf') else ans % MOD