class Solution:
    def minChanges(self, nums: list[int], k: int) -> int:
        MAXX=1024
        INF=float('inf')
        dp=[INF]*MAXX
        dp[0]=0
        for i in range(k):
            count={}
            size=0
            for j in range(i, len(nums), k):
                count[nums[j]]=count.get(nums[j], 0)+1
                size+=1
            min_prev=min(dp)
            new_dp=[min_prev+size]*MAXX
            for x, freq in count.items():
                for mask in range(MAXX):
                    new_dp[mask]=min(
                        new_dp[mask],
                        dp[mask^x]+size-freq
                    )
            dp=new_dp
        return dp[0]