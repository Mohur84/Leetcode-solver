class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        ones=max(map(len, s.split('0')))
        zeros=max(map(len, s.split('1')))
        return ones>zeros