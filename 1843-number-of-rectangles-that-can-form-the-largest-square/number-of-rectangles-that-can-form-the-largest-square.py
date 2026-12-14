class Solution:
    def countGoodRectangles(self, rectangles: List[List[int]]) -> int:
        max_side = max(min(l, w) for l, w in rectangles)
        return sum(min(l, w) == max_side for l, w in rectangles)