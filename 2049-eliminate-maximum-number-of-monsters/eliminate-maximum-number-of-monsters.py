class Solution:
    def eliminateMaximum(self, dist: List[int], speed: List[int]) -> int:
        arrival = sorted((d - 1) // s for d, s in zip(dist, speed))
        for i, time in enumerate(arrival):
            if time < i:
                return i
        return len(dist)