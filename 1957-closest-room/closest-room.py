from sortedcontainers import SortedList
class Solution:
    def closestRoom(self, rooms: List[List[int]], queries: List[List[int]]) -> List[int]:
        rooms.sort(key=lambda x: -x[1])
        indexed_queries = sorted(
            [(min_size, preferred, i) for i, (preferred, min_size) in enumerate(queries)],
            reverse=True
        )
        available = SortedList()
        ans = [-1] * len(queries)
        j = 0
        for min_size, preferred, idx in indexed_queries:
            while j < len(rooms) and rooms[j][1] >= min_size:
                available.add(rooms[j][0])
                j += 1
            if available:
                pos = available.bisect_left(preferred)
                candidates = []
                if pos < len(available):
                    candidates.append(available[pos])
                if pos > 0:
                    candidates.append(available[pos - 1])
                ans[idx] = min(
                    candidates,
                    key=lambda room_id: (abs(room_id - preferred), room_id)
                )
        return ans