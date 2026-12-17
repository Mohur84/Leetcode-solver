from collections import Counter
from functools import lru_cache
class Solution:
    def maxHappyGroups(self, batchSize: int, groups: List[int]) -> int:
        count = [0] * batchSize
        for group in groups:
            count[group % batchSize] += 1
        happy = count[0]
        count[0] = 0
        for i in range(1, batchSize):
            j = batchSize - i
            if i >= j:
                break
            pairs = min(count[i], count[j])
            happy += pairs
            count[i] -= pairs
            count[j] -= pairs
        @lru_cache(None)
        def dp(state, remainder):
            if not any(state):
                return 0
            best = 0
            for i in range(1, batchSize):
                if state[i] == 0:
                    continue
                new_state = list(state)
                new_state[i] -= 1
                best = max(
                    best,
                    (remainder == 0) + dp(tuple(new_state), (remainder + i) % batchSize)
                )
            return best
        return happy + dp(tuple(count), 0)