class Solution:
    def maxArea(
        self,
        h: int,
        w: int,
        horizontalCuts: List[int],
        verticalCuts: List[int]
    ) -> int:
        MOD = 10**9 + 7
        horizontalCuts.sort()
        verticalCuts.sort()
        max_h = max(
            horizontalCuts[0],
            h - horizontalCuts[-1],
            max((horizontalCuts[i] - horizontalCuts[i - 1]
                 for i in range(1, len(horizontalCuts))), default=0)
        )
        max_w = max(
            verticalCuts[0],
            w - verticalCuts[-1],
            max((verticalCuts[i] - verticalCuts[i - 1]
                 for i in range(1, len(verticalCuts))), default=0)
        )
        return (max_h * max_w) % MOD