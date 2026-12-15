from bisect import bisect_left
class Solution:
    def minAbsDifference(self, nums: List[int], goal: int) -> int:
        n = len(nums)
        mid = n // 2
        def get_sums(arr):
            sums = [0]
            for num in arr:
                sums += [s + num for s in sums]
            return sums
        left = get_sums(nums[:mid])
        right = sorted(get_sums(nums[mid:]))
        ans = abs(goal)
        for s in left:
            target = goal - s
            idx = bisect_left(right, target)
            if idx < len(right):
                ans = min(ans, abs(s + right[idx] - goal))
            if idx > 0:
                ans = min(ans, abs(s + right[idx - 1] - goal))
        return ans