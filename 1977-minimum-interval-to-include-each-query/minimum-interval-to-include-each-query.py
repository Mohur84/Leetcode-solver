import heapq
class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()
        sorted_queries = sorted((q, i) for i, q in enumerate(queries))
        heap = []
        ans = [-1] * len(queries)
        j = 0
        for q, idx in sorted_queries:
            while j < len(intervals) and intervals[j][0] <= q:
                left, right = intervals[j]
                heapq.heappush(heap, (right - left + 1, right))
                j += 1
            while heap and heap[0][1] < q:
                heapq.heappop(heap)
            if heap:
                ans[idx] = heap[0][0]
        return ans