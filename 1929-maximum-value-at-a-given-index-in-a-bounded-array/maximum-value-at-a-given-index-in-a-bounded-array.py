class Solution:
    def maxValue(self, n: int, index: int, maxSum: int) -> int:
        def get_sum(peak, length):
            if peak > length:
                return (peak - 1 + peak - length) * length // 2
            return peak * (peak - 1) // 2 + length - peak + 1
        def possible(peak):
            total = (
                get_sum(peak, index)
                + peak
                + get_sum(peak, n - index - 1)
            )
            return total <= maxSum
        left, right = 1, maxSum
        while left < right:
            mid = (left + right + 1) // 2
            if possible(mid):
                left = mid
            else:
                right = mid - 1
        return left