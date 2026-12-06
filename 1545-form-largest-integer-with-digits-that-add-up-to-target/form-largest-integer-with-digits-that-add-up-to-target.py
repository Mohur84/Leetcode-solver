class Solution:
    def largestNumber(self, cost: List[int], target: int) -> str:
        dp = [""] + [None] * target
        for t in range(1, target + 1):
            for digit in range(9, 0, -1):
                c = cost[digit - 1]
                if t >= c and dp[t - c] is not None:
                    candidate = dp[t - c] + str(digit)
                    if dp[t] is None or len(candidate) > len(dp[t]) or (
                        len(candidate) == len(dp[t]) and candidate > dp[t]
                    ):
                        dp[t] = candidate
        return dp[target] if dp[target] is not None else "0"