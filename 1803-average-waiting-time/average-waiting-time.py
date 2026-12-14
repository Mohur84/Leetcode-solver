class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        current_time = 0
        total_waiting = 0
        for arrival, cooking in customers:
            current_time = max(current_time, arrival) + cooking
            total_waiting += current_time - arrival
        return total_waiting / len(customers)