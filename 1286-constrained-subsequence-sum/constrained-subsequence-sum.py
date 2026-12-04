from collections import deque
class Solution:
    def constrainedSubsetSum(self, nums: List[int], k: int) -> int:
        dq = deque()
        dp = [0] * len(nums)
        result = float('-inf')
        for i, num in enumerate(nums):
            while dq and dq[0] < i - k:
                dq.popleft()
            dp[i] = num + (dp[dq[0]] if dq else 0)
            result = max(result, dp[i])
            while dq and dp[dq[-1]] <= dp[i]:
                dq.pop()
            if dp[i] > 0:
                dq.append(i)
        return result