class Solution:
    def addRungs(self, rungs: List[int], dist: int) -> int:
        previous = 0
        ans = 0
        for rung in rungs:
            gap = rung - previous
            ans += (gap - 1) // dist
            previous = rung
        return ans