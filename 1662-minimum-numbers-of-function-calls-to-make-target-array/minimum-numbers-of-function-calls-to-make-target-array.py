class Solution:
    def minOperations(self, nums: List[int]) -> int:
        result = 0
        max_bits = 0
        for num in nums:
            result += num.bit_count()
            max_bits = max(max_bits, num.bit_length())
        return result + max(0, max_bits - 1)