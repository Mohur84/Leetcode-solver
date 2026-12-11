class Solution:
    def restoreMatrix(self, rowSum: List[int], colSum: List[int]) -> List[List[int]]:
        m, n = len(rowSum), len(colSum)
        matrix = [[0] * n for _ in range(m)]
        i = j = 0
        while i < m and j < n:
            value = min(rowSum[i], colSum[j])
            matrix[i][j] = value
            rowSum[i] -= value
            colSum[j] -= value
            if rowSum[i] == 0:
                i += 1
            if colSum[j] == 0:
                j += 1
        return matrix