class Solution:
    def closestToTarget(self, arr: List[int], target: int) -> int:
        prev = set()
        result = float('inf')
        for num in arr:
            curr = {num}
            for value in prev:
                curr.add(value & num)
            for value in curr:
                result = min(result, abs(value - target))
            prev = curr
            if result == 0:
                return 0
        return result