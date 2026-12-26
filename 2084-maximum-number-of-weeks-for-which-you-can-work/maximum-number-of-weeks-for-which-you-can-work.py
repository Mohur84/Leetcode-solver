class Solution:
    def numberOfWeeks(self, milestones: List[int]) -> int:
        total = sum(milestones)
        maximum = max(milestones)
        remaining = total - maximum
        if maximum > remaining + 1:
            return 2 * remaining + 1
        return total