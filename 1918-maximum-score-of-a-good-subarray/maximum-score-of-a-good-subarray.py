class Solution:
    def maximumScore(self, nums: list[int], k: int) -> int:
        left=right=k
        min_val=nums[k]
        ans=min_val
        while left>0 or right<len(nums)-1:
            if left==0:
                right+=1
                min_val=min(min_val, nums[right])
            elif right==len(nums)-1:
                left-=1
                min_val=min(min_val, nums[left])
            elif nums[left-1]>nums[right+1]:
                left-=1
                min_val=min(min_val, nums[left])
            else:
                right+=1
                min_val=min(min_val, nums[right])
            ans=max(ans, min_val*(right-left+1))
        return ans