class Solution:
    def minSumOfLengths(self, arr: List[int], target: int) -> int:
        n = len(arr)
        INF = float('inf')
        best = [INF] * n
        left = 0
        curr_sum = 0
        min_len = INF
        result = INF
        for right in range(n):
            curr_sum += arr[right]
            while curr_sum > target:
                curr_sum -= arr[left]
                left += 1
            if curr_sum == target:
                length = right - left + 1
                if left > 0:
                    result = min(result, length + best[left - 1])
                min_len = min(min_len, length)
            best[right] = min(min_len, best[right - 1] if right > 0 else INF)
        return -1 if result == INF else result