class Solution:
    def minOperations(self, s: str) -> int:
        changes1=sum(ch!=('0' if i%2==0 else '1') for i, ch in enumerate(s))
        changes2=len(s)-changes1
        return min(changes1, changes2)