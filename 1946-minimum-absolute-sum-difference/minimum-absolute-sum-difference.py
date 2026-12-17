from bisect import bisect_left
class Solution:
    def minAbsoluteSumDiff(self, nums1: List[int], nums2: List[int]) -> int:
        MOD = 10**9 + 7
        sorted_nums = sorted(nums1)
        total = 0
        max_gain = 0
        for a, b in zip(nums1, nums2):
            diff = abs(a - b)
            total += diff
            i = bisect_left(sorted_nums, b)
            if i < len(sorted_nums):
                max_gain = max(max_gain, diff - abs(sorted_nums[i] - b))
            if i > 0:
                max_gain = max(max_gain, diff - abs(sorted_nums[i - 1] - b))
        return (total - max_gain) % MOD