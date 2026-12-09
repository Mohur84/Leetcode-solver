import math
class Solution:
    def getMinDistSum(self, positions: List[List[int]]) -> float:
        x = sum(p[0] for p in positions) / len(positions)
        y = sum(p[1] for p in positions) / len(positions)
        def distance(a, b):
            return sum(math.hypot(px - a, py - b) for px, py in positions)
        step = 100.0
        best = distance(x, y)
        while step > 1e-7:
            improved = True
            while improved:
                improved = False
                for dx, dy in ((step, 0), (-step, 0), (0, step), (0, -step)):
                    nx, ny = x + dx, y + dy
                    nd = distance(nx, ny)
                    if nd < best:
                        x, y = nx, ny
                        best = nd
                        improved = True
            step *= 0.5
        return best