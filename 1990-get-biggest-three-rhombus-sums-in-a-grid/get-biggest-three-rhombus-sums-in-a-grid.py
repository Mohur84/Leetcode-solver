class Solution:
    def getBiggestThree(self, grid: List[List[int]]) -> List[int]:
        m, n = len(grid), len(grid[0])
        sums = set()
        for i in range(m):
            for j in range(n):
                sums.add(grid[i][j])
                for k in range(1, min(m, n) // 2 + 1):
                    if i - k < 0 or i + k >= m or j - k < 0 or j + k >= n:
                        continue
                    total = 0
                    for t in range(k):
                        total += grid[i - k + t][j + t]
                        total += grid[i + t][j + k - t]
                        total += grid[i + k - t][j - t]
                        total += grid[i - t][j - k + t]
                    sums.add(total)
        return sorted(sums, reverse=True)[:3]