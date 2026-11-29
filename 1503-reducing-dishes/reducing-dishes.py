class Solution:
    def maxSatisfaction(self, satisfaction: list[int]) -> int:
        satisfaction.sort(reverse=True)
        total=0
        result=0
        for value in satisfaction:
            total+=value
            if total<=0:
                break
            result+=total
        return result