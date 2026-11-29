class Solution:
    def processQueries(self, queries: list[int], m: int) -> list[int]:
        permutation=list(range(1, m+1))
        result=[]
        for q in queries:
            position=permutation.index(q)
            result.append(position)
            permutation.pop(position)
            permutation.insert(0, q)
        return result