class Solution:
    def maxValue(self, events: list[list[int]], k: int) -> int:
        events.sort()
        n=len(events)
        starts=[event[0] for event in events]
        @lru_cache(None)
        def dp(i, remaining):
            if i==n or remaining==0:
                return 0
            next_index=bisect_right(starts, events[i][1])
            take=events[i][2]+dp(next_index, remaining-1)
            skip=dp(i+1, remaining)
            return max(take, skip)
        return dp(0, k)