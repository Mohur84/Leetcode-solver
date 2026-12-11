class Solution:
    def maxSumRangeQuery(self, nums: List[int], requests: List[List[int]]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        freq = [0] * (n + 1)
        for start, end in requests:
            freq[start] += 1
            freq[end + 1] -= 1
        for i in range(1, n):
            freq[i] += freq[i - 1]
        nums.sort()
        freq = freq[:n]
        freq.sort()
        return sum(a * b for a, b in zip(nums, freq)) % MOD