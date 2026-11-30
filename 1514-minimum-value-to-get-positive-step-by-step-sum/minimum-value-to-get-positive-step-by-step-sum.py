class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        prefix_sum=0
        min_prefix=0
        for num in nums:
            prefix_sum+=num
            min_prefix=min(min_prefix, prefix_sum)
        return 1-min_prefix 