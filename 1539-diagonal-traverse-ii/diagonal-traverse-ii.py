from collections import defaultdict
class Solution:
    def findDiagonalOrder(self, nums: List[List[int]]) -> List[int]:
        diagonals = defaultdict(list)
        for i, row in enumerate(nums):
            for j, num in enumerate(row):
                diagonals[i + j].append(num)
        result = []
        for key in sorted(diagonals):
            result.extend(reversed(diagonals[key]))
        return result