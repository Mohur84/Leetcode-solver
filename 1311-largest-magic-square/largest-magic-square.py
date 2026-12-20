class Solution:
    def largestMagicSquare(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        row = [[0] * (n + 1) for _ in range(m)]
        col = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                row[i][j + 1] = row[i][j] + grid[i][j]
                col[i + 1][j] = col[i][j] + grid[i][j]
        for k in range(min(m, n), 1, -1):
            for i in range(m - k + 1):
                for j in range(n - k + 1):
                    target = row[i][j + k] - row[i][j]
                    valid = True
                    for r in range(i, i + k):
                        if row[r][j + k] - row[r][j] != target:
                            valid = False
                            break
                    if not valid:
                        continue
                    for c in range(j, j + k):
                        if col[i + k][c] - col[i][c] != target:
                            valid = False
                            break
                    if not valid:
                        continue
                    diag1 = sum(grid[i + d][j + d] for d in range(k))
                    diag2 = sum(grid[i + d][j + k - 1 - d] for d in range(k))
                    if diag1 == target and diag2 == target:
                        return k
        return 1