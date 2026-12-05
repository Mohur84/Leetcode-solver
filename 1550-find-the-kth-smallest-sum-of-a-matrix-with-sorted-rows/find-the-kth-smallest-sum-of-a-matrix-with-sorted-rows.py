import heapq
class Solution:
    def kthSmallest(self, mat: List[List[int]], k: int) -> int:
        sums = [0]
        for row in mat:
            heap = []
            for s in sums:
                for num in row[:k]:
                    heapq.heappush(heap, s + num)
            sums = [heapq.heappop(heap) for _ in range(min(k, len(heap)))]
        return sums[k - 1]