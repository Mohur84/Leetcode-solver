class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        n=len(s)
        if k>n:
            return False
        freq=Counter(s)
        odd_count=0
        for count in freq.values():
            if count%2!=0:
                odd_count+=1
        return odd_count<=k