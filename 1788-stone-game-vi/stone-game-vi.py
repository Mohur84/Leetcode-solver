class Solution:
    def stoneGameVI(self, aliceValues: List[int], bobValues: List[int]) -> int:
        stones = sorted(
            range(len(aliceValues)),
            key=lambda i: aliceValues[i] + bobValues[i],
            reverse=True
        )
        score = 0
        for turn, i in enumerate(stones):
            if turn % 2 == 0:
                score += aliceValues[i]
            else:
                score -= bobValues[i]
        return (score > 0) - (score < 0)