class Solution:
    def minCharacters(self, a: str, b: str) -> int:
        count_a=[0]*26
        count_b=[0]*26
        for ch in a:
            count_a[ord(ch)-ord('a')]+=1
        for ch in b:
            count_b[ord(ch)-ord('a')]+=1
        n, m=len(a), len(b)
        ans=n+m-max(count_a[i]+count_b[i] for i in range(26))
        for i in range(25):
            change_a=sum(count_a[i+1:])
            change_b=sum(count_b[:i+1])
            ans=min(ans, change_a+sum(count_b[:i+1]))
            change_b=sum(count_b[i+1:])
            change_a=sum(count_a[:i+1])
            ans=min(ans, change_b+change_a)
        return ans