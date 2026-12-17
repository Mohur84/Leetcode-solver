class Solution:
    def getMaximumXor(self, nums: List[int], maximumBit: int) -> List[int]:
        mask = (1 << maximumBit) - 1
        xor_sum = 0
        for num in nums:
            xor_sum ^= num
        result = []
        for i in range(len(nums) - 1, -1, -1):
            result.append(xor_sum ^ mask)
            xor_sum ^= nums[i]
        return result