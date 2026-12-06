import math
class Solution:
    def numPoints(self, darts: List[List[int]], r: int) -> int:
        n = len(darts)
        if n <= 1:
            return n
        def count(cx, cy):
            total = 0
            for x, y in darts:
                if (x - cx) ** 2 + (y - cy) ** 2 <= r * r + 1e-8:
                    total += 1
            return total
        result = 1
        for i in range(n):
            for j in range(i + 1, n):
                x1, y1 = darts[i]
                x2, y2 = darts[j]
                dx = x2 - x1
                dy = y2 - y1
                d2 = dx * dx + dy * dy
                if d2 > 4 * r * r:
                    continue
                d = math.sqrt(d2)
                mx = (x1 + x2) / 2
                my = (y1 + y2) / 2
                h = math.sqrt(max(0, r * r - d2 / 4))
                ox = -dy * h / d
                oy = dx * h / d
                result = max(result, count(mx + ox, my + oy))
                result = max(result, count(mx - ox, my - oy))
        return result