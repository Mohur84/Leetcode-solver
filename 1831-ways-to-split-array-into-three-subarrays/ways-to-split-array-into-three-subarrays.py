class Solution:
    def waysToSplit(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]
        ans = 0
        left = mid = 2
        for i in range(1, n - 1):
            left_sum = prefix[i]
            mid = max(mid, i + 1)
            while mid < n and prefix[mid] - left_sum < left_sum:
                mid += 1
            left = max(left, mid)
            while left < n and prefix[n] - prefix[left] >= prefix[left] - left_sum:
                left += 1
            ans = (ans + left - mid) % MOD
        return ans