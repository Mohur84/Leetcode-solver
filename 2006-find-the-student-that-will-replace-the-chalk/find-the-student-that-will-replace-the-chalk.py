class Solution:
    def chalkReplacer(self, chalk: list[int], k: int) -> int:
        total=sum(chalk)
        k%=total
        for i, needed in enumerate(chalk):
            if k<needed:
                return i
            k-=needed