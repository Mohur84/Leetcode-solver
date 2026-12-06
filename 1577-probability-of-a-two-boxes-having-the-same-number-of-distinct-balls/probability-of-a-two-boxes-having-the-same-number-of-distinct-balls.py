from math import factorial
class Solution:
    def getProbability(self, balls: List[int]) -> float:
        total = sum(balls)
        half = total // 2
        def multinomial(counts):
            result = factorial(sum(counts))
            for x in counts:
                result //= factorial(x)
            return result
        favorable = 0
        total_ways = 0
        def dfs(i, box1, box2, distinct1, distinct2):
            nonlocal favorable, total_ways
            if i == len(balls):
                if sum(box1) == half and sum(box2) == half:
                    ways = 1
                    for j in range(len(balls)):
                        ways *= (
                            factorial(balls[j]) //
                            (factorial(box1[j]) * factorial(box2[j]))
                        )
                    total_ways += ways
                    if distinct1 == distinct2:
                        favorable += ways
                return
            for x in range(balls[i] + 1):
                y = balls[i] - x
                box1.append(x)
                box2.append(y)
                dfs(
                    i + 1,
                    box1,
                    box2,
                    distinct1 + (x > 0),
                    distinct2 + (y > 0)
                )
                box1.pop()
                box2.pop()
        dfs(0, [], [], 0, 0)
        return favorable / total_ways