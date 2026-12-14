class Solution:
    def maximumUniqueSubarray(self, nums: List[int]) -> int:
        seen = set()
        left = 0
        current_sum = 0
        max_sum = 0
        for right, num in enumerate(nums):
            while num in seen:
                seen.remove(nums[left])
                current_sum -= nums[left]
                left += 1
            seen.add(num)
            current_sum += num
            max_sum = max(max_sum, current_sum)
        return max_sum