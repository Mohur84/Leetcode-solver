class Solution:
    def countBalls(self, lowLimit: int, highLimit: int) -> int:
        from collections import Counter
        count = Counter()
        for num in range(lowLimit, highLimit + 1):
            box = sum(int(digit) for digit in str(num))
            count[box] += 1
        return max(count.values())