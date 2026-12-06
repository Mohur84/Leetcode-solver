from functools import cache
from math import comb
class Solution:
    def getProbability(self, balls: list[int]) -> float:
        total = sum(balls)
        half = total // 2
        remaining = [0] * (len(balls) + 1)
        for index in range(len(balls) - 1, -1, -1):
            remaining[index] = remaining[index + 1] + balls[index]
        @cache
        def count(index, in_first, difference):
            if index == len(balls):
                return int(in_first == half and difference == 0)
            quantity = balls[index]
            minimum = max(0, half - in_first - remaining[index + 1])
            maximum = min(quantity, half - in_first)
            ways = 0
            for take in range(minimum, maximum + 1):
                delta = (take > 0) - (take < quantity)
                ways += comb(quantity, take) * count(index + 1, in_first + take, difference + delta)
            return ways
        return count(0, 0, 0) / comb(total, half)