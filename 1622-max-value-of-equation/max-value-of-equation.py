from collections import deque
class Solution:
    def findMaxValueOfEquation(self, points: List[List[int]], k: int) -> int:
        dq = deque()
        result = float('-inf')
        for x, y in points:
            while dq and x - dq[0][0] > k:
                dq.popleft()
            if dq:
                result = max(result, x + y + dq[0][1])
            value = y - x
            while dq and dq[-1][1] <= value:
                dq.pop()
            dq.append((x, value))
        return result