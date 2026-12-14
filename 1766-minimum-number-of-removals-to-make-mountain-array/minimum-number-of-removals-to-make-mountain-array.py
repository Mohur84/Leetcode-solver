from bisect import bisect_left
class Solution:
    def minimumMountainRemovals(self, nums: List[int]) -> int:
        n = len(nums)
        def lis_lengths(arr):
            tails = []
            lengths = [0] * len(arr)
            for i, num in enumerate(arr):
                pos = bisect_left(tails, num)
                if pos == len(tails):
                    tails.append(num)
                else:
                    tails[pos] = num
                lengths[i] = pos + 1
            return lengths
        left = lis_lengths(nums)
        right = lis_lengths(nums[::-1])[::-1]
        longest = 0
        for i in range(1, n - 1):
            if left[i] > 1 and right[i] > 1:
                longest = max(longest, left[i] + right[i] - 1)
        return n - longest