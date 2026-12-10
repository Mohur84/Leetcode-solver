class Solution:
    def getWinner(self, arr: List[int], k: int) -> int:
        winner = arr[0]
        wins = 0
        for num in arr[1:]:
            if winner > num:
                wins += 1
            else:
                winner = num
                wins = 1
            if wins == k:
                return winner
        return winner