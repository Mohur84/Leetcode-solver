class Solution:
    def twoEggDrop(self, n: int) -> int:
        moves = 0
        while moves * (moves + 1) // 2 < n:
            moves += 1
        return moves