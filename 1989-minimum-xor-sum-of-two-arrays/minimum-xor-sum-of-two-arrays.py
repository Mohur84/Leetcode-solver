class Solution:
    def minimumXORSum(self, nums1: list[int], nums2: list[int]) -> int:
        n=len(nums1)
        @lru_cache(None)
        def dp(mask):
            i=mask.bit_count()
            if i==n:
                return 0
            ans=float('inf')
            for j in range(n):
                if not (mask&(1<<j)):
                    ans=min(
                        ans,
                        (nums1[i]^nums2[j])+dp(mask|(1<<j))
                    )
            return ans
        return dp(0)