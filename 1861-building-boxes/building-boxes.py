class Solution:
    def minimumBoxes(self, n: int) -> int:
        height=0
        total=0
        while total+(height+1)*(height+2)//2<=n:
            height+=1
            total+=height*(height+1)//2
        base=height*(height+1)//2
        remaining=n-total
        extra=0
        while remaining>0:
            extra+=1
            remaining-=extra
        return base+extra