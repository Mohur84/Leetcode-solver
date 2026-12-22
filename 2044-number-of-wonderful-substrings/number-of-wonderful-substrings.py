class Solution:
    def wonderfulSubstrings(self, word: str) -> int:
        count=[0]*(1<<10)
        count[0]=1
        mask=0
        ans=0
        for ch in word:
            mask^=1<<(ord(ch)-ord('a'))
            ans+=count[mask]
            for i in range(10):
                ans+=count[mask ^ (1<<i)]
            count[mask]+=1
        return ans