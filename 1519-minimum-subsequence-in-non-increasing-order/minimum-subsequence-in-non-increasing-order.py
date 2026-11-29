class Solution:
    def minSubsequence(self, nums: list[int]) -> list[int]:
        nums.sort(reverse=True)
        total=sum(nums)
        selected_sum=0
        result=[]
        for num in nums:
            selected_sum+=num
            result.append(num)
            remaining_sum=total-selected_sum
            if selected_sum>remaining_sum:
                break
        return result