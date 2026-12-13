import math
class Solution:
    def bestCoordinate(self, towers: List[List[int]], radius: int) -> List[int]:
        best_quality = -1
        result = [0, 0]
        for x in range(51):
            for y in range(51):
                quality = 0
                for tx, ty, q in towers:
                    dist = math.sqrt((x - tx) ** 2 + (y - ty) ** 2)
                    if dist <= radius:
                        quality += math.floor(q / (1 + dist))
                if quality > best_quality:
                    best_quality = quality
                    result = [x, y]
        return result