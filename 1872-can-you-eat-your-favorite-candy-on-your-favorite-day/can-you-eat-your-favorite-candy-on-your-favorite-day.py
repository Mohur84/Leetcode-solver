class Solution:
    def canEat(self, candiesCount: List[int], queries: List[List[int]]) -> List[bool]:
        prefix = [0]
        for count in candiesCount:
            prefix.append(prefix[-1] + count)
        result = []
        for favoriteType, favoriteDay, dailyCap in queries:
            min_eat = favoriteDay + 1
            max_eat = (favoriteDay + 1) * dailyCap
            type_start = prefix[favoriteType]
            type_end = prefix[favoriteType + 1]
            result.append(
                min_eat <= type_end and max_eat > type_start
            )
        return result