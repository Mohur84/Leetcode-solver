class Solution:
    def minElements(self, nums: list[int], limit: int, goal: int) -> int:
        diff=abs(goal-sum(nums))
        return (diff+limit-1)//limit