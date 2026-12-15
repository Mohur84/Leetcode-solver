class Solution:
    def maximumScore(self, nums: List[int], multipliers: List[int]) -> int:
        n = len(nums)
        m = len(multipliers)
        dp = [0] * (m + 1)
        for i in range(m - 1, -1, -1):
            new_dp = [0] * (m + 1)
            for left in range(i, -1, -1):
                right = n - 1 - (i - left)
                take_left = multipliers[i] * nums[left] + dp[left + 1]
                take_right = multipliers[i] * nums[right] + dp[left]
                new_dp[left] = max(take_left, take_right)
            dp = new_dp
        return dp[0]