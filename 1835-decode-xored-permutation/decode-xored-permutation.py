class Solution:
    def decode(self, encoded: list[int]) -> list[int]:
        n=len(encoded)+1
        total=0
        for i in range(1, n+1):
            total ^=i
        odd=0
        for i in range(1, n-1, 2):
            odd ^=encoded[i]
        first=total^odd
        result=[first]
        for num in encoded:
            result.append(result[-1]^num)
        return result