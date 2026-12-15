class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        count=Counter(nums)
        return sum(num for num, freq in count.items() if freq==1)