import heapq
class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        indexed = sorted(
            (enqueue, processing, i)
            for i, (enqueue, processing) in enumerate(tasks)
        )
        result = []
        heap = []
        time = 0
        i = 0
        n = len(tasks)
        while i < n or heap:
            if not heap and time < indexed[i][0]:
                time = indexed[i][0]
            while i < n and indexed[i][0] <= time:
                enqueue, processing, idx = indexed[i]
                heapq.heappush(heap, (processing, idx))
                i += 1
            processing, idx = heapq.heappop(heap)
            result.append(idx)
            time += processing
        return result