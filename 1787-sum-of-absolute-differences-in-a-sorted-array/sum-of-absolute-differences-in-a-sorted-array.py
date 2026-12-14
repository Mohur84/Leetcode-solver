class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
        n = len(nums)
        total = sum(nums)
        prefix = 0
        result = []
        for i, num in enumerate(nums):
            left = num * i - prefix
            right = (total - prefix - num) - num * (n - i - 1)
            result.append(left + right)
            prefix += num
        return result