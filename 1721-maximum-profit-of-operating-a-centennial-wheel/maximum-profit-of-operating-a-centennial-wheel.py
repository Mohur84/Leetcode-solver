class Solution:
    def minOperationsMaxProfit(self, customers: List[int], boardingCost: int, runningCost: int) -> int:
        waiting = 0
        profit = 0
        max_profit = 0
        rotations = 0
        best_rotation = -1
        i = 0
        while i < len(customers) or waiting > 0:
            if i < len(customers):
                waiting += customers[i]
                i += 1
            boarded = min(4, waiting)
            waiting -= boarded
            rotations += 1
            profit += boarded * boardingCost - runningCost
            if profit > max_profit:
                max_profit = profit
                best_rotation = rotations
        return best_rotation