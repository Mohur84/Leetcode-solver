class Solution:
    def sumOddLengthSubarrays(self, arr: List[int]) -> int:
        n = len(arr)
        total = 0
        for i, num in enumerate(arr):
            subarrays = (i + 1) * (n - i)
            odd_count = (subarrays + 1) // 2
            total += num * odd_count
        return total