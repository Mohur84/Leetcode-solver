import heapq
class Solution:
    def minimumDeviation(self, nums: List[int]) -> int:
        heap = []
        minimum = float('inf')
        for num in nums:
            if num % 2:
                num *= 2
            heap.append(-num)
            minimum = min(minimum, num)
        heapq.heapify(heap)
        result = float('inf')
        while True:
            maximum = -heapq.heappop(heap)
            result = min(result, maximum - minimum)
            if maximum % 2 == 1:
                break
            maximum //= 2
            minimum = min(minimum, maximum)
            heapq.heappush(heap, -maximum)
        return result