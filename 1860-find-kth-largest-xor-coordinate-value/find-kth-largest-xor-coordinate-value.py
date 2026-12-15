class Solution:
    def kthLargestValue(self, matrix: list[list[int]], k: int) -> int:
        m, n=len(matrix), len(matrix[0])
        values=[]
        for i in range(m):
            for j in range(n):
                if i>0:
                    matrix[i][j]^=matrix[i-1][j]
                if j>0:
                    matrix[i][j]^=matrix[i][j-1]
                if i>0 and j>0:
                    matrix[i][j]^=matrix[i-1][j-1]
                values.append(matrix[i][j])
        values.sort(reverse=True)
        return values[k-1]