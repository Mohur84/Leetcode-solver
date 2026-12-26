import heapq
class Solution:
    def smallestChair(self, times: List[List[int]], targetFriend: int) -> int:
        events = sorted(
            (arrival, departure, i)
            for i, (arrival, departure) in enumerate(times)
        )
        available = list(range(len(times)))
        heapq.heapify(available)
        occupied = []
        for arrival, departure, friend in events:
            while occupied and occupied[0][0] <= arrival:
                _, chair = heapq.heappop(occupied)
                heapq.heappush(available, chair)
            chair = heapq.heappop(available)
            if friend == targetFriend:
                return chair
            heapq.heappush(occupied, (departure, chair))