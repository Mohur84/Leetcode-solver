class Solution:
    def findPeakGrid(self, mat: List[List[int]]) -> List[int]:
        m, n = len(mat), len(mat[0])
        left, right = 0, n - 1
        while left <= right:
            mid = (left + right) // 2
            row = 0
            for r in range(m):
                if mat[r][mid] > mat[row][mid]:
                    row = r
            if mid > 0 and mat[row][mid - 1] > mat[row][mid]:
                right = mid - 1
            elif mid < n - 1 and mat[row][mid + 1] > mat[row][mid]:
                left = mid + 1
            else:
                return [row, mid]