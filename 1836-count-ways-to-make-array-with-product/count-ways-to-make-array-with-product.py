class Solution:
    def waysToFillArray(self, queries: list[list[int]]) -> list[int]:
        MOD=10**9+7
        ans=[]
        for n, k in queries:
            ways=1
            d=2
            while d*d<=k:
                if k%d==0:
                    count=0
                    while k%d==0:
                        k//=d
                        count+=1
                    ways=ways*comb(n+count-1, count)%MOD
                d+=1
            if k>1:
                ways=ways*n%MOD
            ans.append(ways)
        return ans