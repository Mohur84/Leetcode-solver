class Solution:
    def isCovered(self, ranges: list[list[int]], left: int, right: int) -> bool:
        covered=[False]*51
        for start, end in ranges:
            for i in range(start, end+1):
                covered[i]=True
        return all(covered[i] for i in range(left, right+1))