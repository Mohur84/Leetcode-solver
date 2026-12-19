class Solution:
    def minSpeedOnTime(self, dist: List[int], hour: float) -> int:
        n = len(dist)
        if hour <= n - 1:
            return -1
        def can_arrive(speed):
            time = 0
            for d in dist[:-1]:
                time += (d + speed - 1) // speed
            time += dist[-1] / speed
            return time <= hour
        left, right = 1, 10**7
        while left < right:
            mid = (left + right) // 2
            if can_arrive(mid):
                right = mid
            else:
                left = mid + 1
        return left if can_arrive(left) else -1