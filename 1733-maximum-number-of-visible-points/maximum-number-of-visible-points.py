import math
class Solution:
    def visiblePoints(self, points: List[List[int]], angle: int, location: List[int]) -> int:
        same = 0
        angles = []
        x, y = location
        for px, py in points:
            dx = px - x
            dy = py - y
            if dx == 0 and dy == 0:
                same += 1
            else:
                angles.append(math.degrees(math.atan2(dy, dx)))
        angles.sort()
        angles += [a + 360 for a in angles]
        left = 0
        best = 0
        for right in range(len(angles)):
            while angles[right] - angles[left] > angle:
                left += 1
            best = max(best, right - left + 1)
        return best + same