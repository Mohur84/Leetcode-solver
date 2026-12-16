class Solution:
    def maxScore(self, nums: list[int]) -> int:
        n=len(nums)
        @lru_cache(None)
        def dp(mask):
            if mask==(1<<n)-1:
                return 0
            operation=mask.bit_count()//2+1
            best=0
            for i in range(n):
                if mask & (1<<i):
                    continue
                for j in range(i+1, n):
                    if mask&(1<<j):
                        continue
                    new_mask=mask|(1<<i)|(1<<j)
                    score=operation*gcd(nums[i], nums[j])
                    best=max(best, score+dp(new_mask))
            return best
        return dp(0)