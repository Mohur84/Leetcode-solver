from bisect import bisect_left
class Solution:
    def minOperations(self, target: List[int], arr: List[int]) -> int:
        positions = {num: i for i, num in enumerate(target)}
        lis = []
        for num in arr:
            if num not in positions:
                continue
            idx = bisect_left(lis, positions[num])
            if idx == len(lis):
                lis.append(positions[num])
            else:
                lis[idx] = positions[num]
        return len(target) - len(lis)