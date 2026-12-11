class Solution:
    def minSubarray(self, nums: List[int], p: int) -> int:
        target = sum(nums) % p
        if target == 0:
            return 0
        prefix = 0
        seen = {0: -1}
        result = len(nums)
        for i, num in enumerate(nums):
            prefix = (prefix + num) % p
            needed = (prefix - target) % p
            if needed in seen:
                result = min(result, i - seen[needed])
            seen[prefix] = i
        return result if result < len(nums) else -1