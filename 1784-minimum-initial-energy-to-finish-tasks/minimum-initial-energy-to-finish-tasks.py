class Solution:
    def minimumEffort(self, tasks: List[List[int]]) -> int:
        tasks.sort(key=lambda x: x[0] - x[1])
        total = 0
        ans = 0
        for actual, minimum in tasks:
            ans = max(ans, total + minimum)
            total += actual
        return ans