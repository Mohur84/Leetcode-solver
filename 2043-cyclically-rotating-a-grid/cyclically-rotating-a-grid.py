class Solution:
    def rotateGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m, n = len(grid), len(grid[0])
        for layer in range(min(m, n) // 2):
            cells = []
            top, left = layer, layer
            bottom, right = m - 1 - layer, n - 1 - layer
            for j in range(left, right + 1):
                cells.append((top, j))
            for i in range(top + 1, bottom + 1):
                cells.append((i, right))
            for j in range(right - 1, left - 1, -1):
                cells.append((bottom, j))
            for i in range(bottom - 1, top, -1):
                cells.append((i, left))
            values = [grid[i][j] for i, j in cells]
            shift = k % len(values)
            values = values[shift:] + values[:shift]
            for (i, j), value in zip(cells, values):
                grid[i][j] = value
        return grid