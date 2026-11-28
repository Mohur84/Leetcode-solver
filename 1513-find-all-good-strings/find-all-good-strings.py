class Solution:
    def findGoodStrings(self, n: int, s1: str, s2: str, evil: str) -> int:
        MOD=10**9+7
        m=len(evil)
        lps=[0]*m
        length=0
        i=1
        while i<m:
            if evil[i]==evil[length]:
                length+=1
                lps[i]=length
                i+=1
            elif length>0:
                length=lps[length-1]
            else:
                lps[i]=0
                i+=1
        @lru_cache(None)
        def dfs(pos, matched, tight_low, tight_high):
            if pos==n:
                return 1
            low=ord(s1[pos]) if tight_low else ord('a')
            high=ord(s2[pos]) if tight_high else ord('z')
            ans=0
            for c in range(low, high+1):
                j=matched
                ch=chr(c)
                while j>0 and evil[j]!=ch:
                    j=lps[j-1]
                if evil[j]==ch:
                    j+=1
                if j==m:
                    continue
                new_low=tight_low and (ch==s1[pos])
                new_high=tight_high and (ch==s2[pos])
                ans+=dfs(
                    pos+1,
                    j,
                    new_low,
                    new_high
                )
                ans%=MOD
            return ans
        return dfs(0, 0, True, True)