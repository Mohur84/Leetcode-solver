class Solution:
    def maxSumMinProduct(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]
        stack = []
        ans = 0
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] > nums[i]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                total = prefix[i] - prefix[left + 1]
                ans = max(ans, nums[mid] * total)
            stack.append(i)
        return ans % MOD