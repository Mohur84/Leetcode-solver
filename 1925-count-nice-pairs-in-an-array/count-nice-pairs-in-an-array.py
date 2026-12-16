class Solution:
    def countNicePairs(self, nums: list[int]) -> int:
        MOD=10**9+7
        from collections import Counter
        count=Counter()
        ans=0
        for num in nums:
            key=num-int(str(num)[::-1])
            ans=(ans+count[key])%MOD
            count[key]+=1
        return ans